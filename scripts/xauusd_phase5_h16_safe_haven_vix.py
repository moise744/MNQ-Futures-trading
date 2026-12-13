"""XAU/USD Phase 5 -- Hypothesis H16 (safe-haven co-movement with VIX)
test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H16_PREREGISTRATION.md`, including the
H4-derived sign-gate and the pre-registered acute-stress robustness check.
Nothing here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
VIX_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_vixcls.csv"
WORST_CASE_INFLATION = 1.0


def load_vix() -> pd.Series:
    d = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    s = d.set_index("observation_date")["VIXCLS"].ffill().dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print(f"Loading gold {SAMPLE_START} -> {SAMPLE_END}...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    gold_daily = resample(gold_df, "D")[["timestamp", "close", "spread"]]
    print(f"  {len(gold_daily):,} gold daily bars")

    print("Loading VIX (FRED VIXCLS)...")
    vix = load_vix()
    print(f"  {len(vix):,} VIX daily observations, {vix.index.min()} -> {vix.index.max()}")

    gold_daily["date"] = gold_daily["timestamp"].dt.normalize()
    vix_df = vix.rename("vix").to_frame()
    vix_df["date"] = vix_df.index.normalize()
    merged = pd.merge(gold_daily, vix_df[["date", "vix"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    print(f"  Merged rows: {len(merged):,}")

    merged["vix_change"] = merged["vix"].diff()
    merged["gold_return"] = merged["close"].diff()
    merged["entry_spread"] = merged["spread"]
    merged["exit_spread"] = merged["spread"].shift(-1)
    valid = merged.dropna(subset=["vix_change", "gold_return"]).reset_index(drop=True)
    print(f"  Valid pairs: {len(valid):,}")

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY) -- correlation(vix_change, gold_return), full sample -- requires p<0.05 AND positive")
    print("=" * 70)
    corr_result = block_bootstrap_correlation(
        valid["vix_change"].tolist(), valid["gold_return"].tolist(),
        block_size=5, n_bootstrap=2000, seed=0,
    )
    print(f"  n={corr_result.n_observations}  r={corr_result.point_estimate:+.4f}  "
          f"CI=[{corr_result.ci_low:+.4f}, {corr_result.ci_high:+.4f}]  p={corr_result.p_value:.4f}")

    print("\n" + "=" * 70)
    print("SECONDARY (reported, non-gating) -- acute-stress (top decile |vix_change|) vs routine days")
    print("=" * 70)
    threshold = valid["vix_change"].abs().quantile(0.90)
    acute = valid[valid["vix_change"].abs() >= threshold]
    routine = valid[valid["vix_change"].abs() < threshold]
    acute_result = block_bootstrap_correlation(acute["vix_change"].tolist(), acute["gold_return"].tolist(),
                                                 block_size=3, n_bootstrap=2000, seed=0)
    routine_result = block_bootstrap_correlation(routine["vix_change"].tolist(), routine["gold_return"].tolist(),
                                                   block_size=5, n_bootstrap=2000, seed=0)
    print(f"  ACUTE (n={acute_result.n_observations}, |vix_change|>={threshold:.2f}): r={acute_result.point_estimate:+.4f}  p={acute_result.p_value:.4f}")
    print(f"  ROUTINE (n={routine_result.n_observations}): r={routine_result.point_estimate:+.4f}  p={routine_result.p_value:.4f}")

    gate1_pass = corr_result.significant_at_05 and corr_result.point_estimate > 0
    if not corr_result.significant_at_05:
        decision, reason = "FALSIFIED", f"p={corr_result.p_value:.4f} >= 0.05"
    elif corr_result.point_estimate <= 0:
        decision, reason = "FALSIFIED (wrong-signed)", \
            f"p={corr_result.p_value:.4f} < 0.05 but r={corr_result.point_estimate:+.4f} is NOT positive"
    else:
        print("\n" + "=" * 70)
        print("GATE 2 -- implied same-day co-movement magnitude")
        print("=" * 70)
        trade_side = np.sign(valid["vix_change"])
        signed_return = trade_side * valid["gold_return"]
        gate2_result = block_bootstrap_mean(signed_return.tolist(), block_size=5, n_bootstrap=2000, seed=0)
        print(f"  n={gate2_result.n_observations}  mean={gate2_result.point_estimate:+.4f}  p={gate2_result.p_value:.4f}")

        cost_valid = valid.dropna(subset=["exit_spread"])
        best_case = np.array([
            round_trip_spread_cost_points(e, x) for e, x in zip(cost_valid["entry_spread"], cost_valid["exit_spread"])
        ])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_worst_case_cost = float(worst_case.mean())
        print(f"  mean worst-case round-trip cost = {mean_worst_case_cost:.4f}")

        if gate2_result.point_estimate > mean_worst_case_cost:
            decision = "CATEGORY C (statistically real AND magnitude exceeds cost -- execution-timing caveat applies, Section 4)"
        else:
            decision = "CATEGORY B (statistically real, magnitude does NOT exceed cost)"
        reason = f"Gate 1 r={corr_result.point_estimate:+.4f} p={corr_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.4f} vs cost {mean_worst_case_cost:.4f}"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H16_safe_haven_vix_comovement",
        description="Contemporaneous correlation between daily VIX change and gold return, directionally gated (positive predicted), with acute-stress robustness check",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "proxy": "VIXCLS"},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=corr_result.n_observations,
        sharpe_ratio=None,
        return_series=valid["gold_return"].tolist(),
        return_series_horizon="1_day",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
