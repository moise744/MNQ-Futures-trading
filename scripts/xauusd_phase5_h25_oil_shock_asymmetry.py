"""XAU/USD Phase 5 -- Hypothesis H25 (asymmetric gold reaction to large oil
shocks) test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H25_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import deflated_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_difference, block_bootstrap_mean
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import load_all_trials, log_trial
from scripts.xauusd_phase5_h24_oil_gold import load_oil

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
SHOCK_STD_WINDOW = 60
SHOCK_MULTIPLIER = 1.0
WORST_CASE_INFLATION = 1.0


def main():
    print(f"Loading gold {SAMPLE_START} -> {SAMPLE_END}...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    gold_daily = resample(gold_df, "D")[["timestamp", "close", "spread"]]

    print("Loading WTI crude oil (FRED DCOILWTICO)...")
    oil = load_oil()
    oil_daily = oil.resample("D").last().dropna()

    gold_daily["date"] = gold_daily["timestamp"].dt.normalize()
    oil_df = oil_daily.rename("oil_close").to_frame()
    oil_df["date"] = oil_df.index.normalize()
    merged = pd.merge(gold_daily, oil_df[["date", "oil_close"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    print(f"  Merged rows: {len(merged):,}")

    merged["oil_return"] = merged["oil_close"].diff()
    merged["oil_return_lag1"] = merged["oil_return"].shift(1)
    merged["oil_shock_std"] = merged["oil_return"].shift(1).rolling(SHOCK_STD_WINDOW, min_periods=SHOCK_STD_WINDOW).std()
    merged["gold_reaction"] = merged["close"].diff()
    merged["entry_spread"] = merged["spread"]
    merged["exit_spread"] = merged["spread"].shift(-1)

    valid = merged.dropna(subset=["oil_return_lag1", "oil_shock_std", "gold_reaction"]).reset_index(drop=True)
    print(f"  Valid rows (with causal shock-std): {len(valid):,}")

    pos_shock = valid[valid["oil_return_lag1"] >= SHOCK_MULTIPLIER * valid["oil_shock_std"]]
    neg_shock = valid[valid["oil_return_lag1"] <= -SHOCK_MULTIPLIER * valid["oil_shock_std"]]
    print(f"  Positive-shock days: {len(pos_shock):,}   Negative-shock days: {len(neg_shock):,}")

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY) -- difference(gold reaction | positive oil shock, gold reaction | negative oil shock)")
    print("=" * 70)
    diff_result = block_bootstrap_difference(
        pos_shock["gold_reaction"].tolist(), neg_shock["gold_reaction"].tolist(),
        block_size_a=3, block_size_b=3, n_bootstrap=2000, seed=0,
    )
    print(f"  mean|positive shock={pos_shock['gold_reaction'].mean():+.4f}  "
          f"mean|negative shock={neg_shock['gold_reaction'].mean():+.4f}")
    print(f"  diff={diff_result.point_estimate:+.4f}  CI=[{diff_result.ci_low:+.4f}, {diff_result.ci_high:+.4f}]  "
          f"p={diff_result.p_value:.4f}")

    gate1_pass = diff_result.significant_at_05 and diff_result.point_estimate > 0
    logged_series = pos_shock["gold_reaction"].tolist()
    if not diff_result.significant_at_05:
        decision, reason = "FALSIFIED", f"p={diff_result.p_value:.4f} >= 0.05"
    elif diff_result.point_estimate <= 0:
        decision, reason = "FALSIFIED (wrong-signed)", f"p={diff_result.p_value:.4f} < 0.05 but diff is NOT positive"
    else:
        print("\n" + "=" * 70)
        print("GATE 2 -- positive-shock group cost-net check")
        print("=" * 70)
        gate2_result = block_bootstrap_mean(pos_shock["gold_reaction"].tolist(), block_size=3, n_bootstrap=2000, seed=0)
        print(f"  n={gate2_result.n_observations}  mean={gate2_result.point_estimate:+.4f}  p={gate2_result.p_value:.4f}")

        cost_valid = pos_shock.dropna(subset=["exit_spread"])
        best_case = np.array([
            round_trip_spread_cost_points(e, x) for e, x in zip(cost_valid["entry_spread"], cost_valid["exit_spread"])
        ])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_cost = float(worst_case.mean())
        print(f"  mean worst-case round-trip cost = {mean_cost:.4f}")
        print(f"  Exceeds cost? {gate2_result.point_estimate > mean_cost}")

        if gate2_result.point_estimate > mean_cost:
            decision, reason = "CATEGORY C", f"p={diff_result.p_value:.4f}, positive-shock mean {gate2_result.point_estimate:.4f} exceeds cost {mean_cost:.4f}"
        else:
            decision, reason = "CATEGORY B", f"p={diff_result.p_value:.4f}, positive-shock mean {gate2_result.point_estimate:.4f} does not exceed cost {mean_cost:.4f}"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H25_asymmetric_oil_shock_gold_reaction",
        description="Asymmetric gold reaction to large positive vs negative lagged oil shocks (60d trailing std threshold), directionally gated",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "shock_std_window": SHOCK_STD_WINDOW, "shock_multiplier": SHOCK_MULTIPLIER},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=diff_result.n_observations,
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="1_day",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")

    print("\n" + "=" * 70)
    print("DSR CHECK (mandatory per standing requirement)")
    print("=" * 70)
    trials = load_all_trials()
    trial_sharpes = [sharpe_ratio(t.return_series) for t in trials if t.return_series and len(t.return_series) >= 3]
    n_trials = len(trials)
    if len(logged_series) >= 3 and np.std(logged_series) > 0:
        dsr = deflated_sharpe_ratio(logged_series, trial_sharpes, n_trials=n_trials)
        print(f"  H25 Sharpe = {dsr.sharpe_ratio:+.5f}")
        print(f"  Naive PSR (vs SR=0) = {dsr.psr_result.psr:.4f}")
        print(f"  Expected max SR under null (N={n_trials}) = {dsr.expected_max_sharpe_under_null:+.5f}")
        print(f"  DSR = {dsr.dsr:.4f}")


if __name__ == "__main__":
    main()
