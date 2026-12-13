"""XAU/USD Phase 5 -- Hypothesis H6 (real-yield sensitivity) test.
Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H6_PREREGISTRATION.md`, including the
H4-derived fix: Gate 1 requires BOTH significance AND the predicted
(negative) sign to pass. Nothing here may be adjusted based on the result
(RESEARCH_RULES.md 0.20).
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

SAMPLE_START = "2003-05-05"
SAMPLE_END = "2018-12-31"
MACRO_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
WORST_CASE_INFLATION = 1.0


def load_real_yield() -> pd.Series:
    d = pd.read_csv(MACRO_DIR / "fred_dfii10.csv", parse_dates=["observation_date"])
    s = d.set_index("observation_date")["DFII10"].ffill().dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print(f"Loading gold {SAMPLE_START} -> {SAMPLE_END}...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    gold_monthly = resample(gold_df, "M")[["timestamp", "close", "spread"]]
    print(f"  {len(gold_monthly):,} gold month-end bars")

    print("Loading real yield (FRED DFII10)...")
    real_yield = load_real_yield()
    ry_monthly = real_yield.resample("M").last()
    print(f"  {len(ry_monthly):,} real-yield month-end observations, "
          f"{ry_monthly.index.min()} -> {ry_monthly.index.max()}")

    gold_monthly["ym"] = gold_monthly["timestamp"].dt.to_period("M")
    ry_df = ry_monthly.rename("real_yield").to_frame()
    ry_df["ym"] = ry_df.index.to_period("M")
    merged = pd.merge(gold_monthly, ry_df[["ym", "real_yield"]], on="ym", how="inner").sort_values("ym").reset_index(drop=True)
    print(f"  Merged rows: {len(merged):,}")

    merged["real_yield_change"] = merged["real_yield"].diff()
    merged["holding_return"] = merged["close"].shift(-1) - merged["close"]
    merged["entry_spread"] = merged["spread"]
    merged["exit_spread"] = merged["spread"].shift(-1)

    valid = merged.dropna(subset=["real_yield_change", "holding_return"]).reset_index(drop=True)
    print(f"  Valid pairs: {len(valid):,}  Range: {valid['timestamp'].min()} -> {valid['timestamp'].max()}")

    print("\n" + "=" * 70)
    print("GATE 1 -- correlation(real_yield_change, gold_holding_return) -- requires p<0.05 AND negative sign")
    print("=" * 70)
    corr_result = block_bootstrap_correlation(
        valid["real_yield_change"].tolist(), valid["holding_return"].tolist(),
        block_size=3, n_bootstrap=2000, seed=0,
    )
    print(f"  n={corr_result.n_observations}  r={corr_result.point_estimate:+.4f}  "
          f"CI=[{corr_result.ci_low:+.4f}, {corr_result.ci_high:+.4f}]  p={corr_result.p_value:.4f}")

    gate1_pass = corr_result.significant_at_05 and corr_result.point_estimate < 0
    if not corr_result.significant_at_05:
        decision, reason = "FALSIFIED", f"p={corr_result.p_value:.4f} >= 0.05"
    elif corr_result.point_estimate >= 0:
        decision, reason = "FALSIFIED (wrong-signed)", \
            f"p={corr_result.p_value:.4f} < 0.05 but r={corr_result.point_estimate:+.4f} is POSITIVE, opposite the predicted direction -- mechanism not supported"
    else:
        decision, reason = None, None  # proceed to Gate 2

    if gate1_pass:
        print("  Gate 1 PASSES (significant and negative, matching the predicted mechanism).")
        print("\n" + "=" * 70)
        print("GATE 2 -- implied trading rule: trade_side = -sign(real_yield_change)")
        print("=" * 70)
        trade_side = -np.sign(valid["real_yield_change"])
        signed_return = trade_side * valid["holding_return"]
        gate2_result = block_bootstrap_mean(signed_return.tolist(), block_size=3, n_bootstrap=2000, seed=0)
        print(f"  n={gate2_result.n_observations}  mean={gate2_result.point_estimate:+.4f}  "
              f"CI=[{gate2_result.ci_low:+.4f}, {gate2_result.ci_high:+.4f}]  p={gate2_result.p_value:.4f}")

        best_case = np.array([
            round_trip_spread_cost_points(e, x)
            for e, x in zip(valid["entry_spread"], valid["exit_spread"])
        ])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_worst_case_cost = float(worst_case.mean())
        print(f"  mean worst-case round-trip cost = {mean_worst_case_cost:.4f} points")
        print(f"  Exceeds cost? {gate2_result.point_estimate > mean_worst_case_cost}")

        if gate2_result.point_estimate > mean_worst_case_cost:
            decision = "CATEGORY C (statistically real AND cost-net tradable)"
            reason = (f"Gate 1 p={corr_result.p_value:.4f} r={corr_result.point_estimate:+.4f}, "
                      f"Gate 2 mean {gate2_result.point_estimate:.4f} exceeds cost {mean_worst_case_cost:.4f}")
        else:
            decision = "CATEGORY B (statistically real, NOT cost-net tradable)"
            reason = (f"Gate 1 p={corr_result.p_value:.4f} r={corr_result.point_estimate:+.4f}, "
                      f"Gate 2 mean {gate2_result.point_estimate:.4f} does not exceed cost {mean_worst_case_cost:.4f}")
    else:
        print(f"  Gate 1 FAILS: {reason}")

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H6_real_yield_sensitivity",
        description="Correlation between monthly real-yield (DFII10) change and next-month gold return, directionally gated (negative predicted)",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "series": "DFII10"},
        fold_or_split="development_2003_2018",
        phase="5",
        n_bets=corr_result.n_observations,
        sharpe_ratio=None,
        return_series=valid["holding_return"].tolist(),
        return_series_horizon="1_month",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
