"""XAU/USD Phase 5 -- Hypothesis H9 (turn-of-month return effect) test.
Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H9_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference, block_bootstrap_mean
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
FIRST_N_DAYS = 3
WORST_CASE_INFLATION = 1.0


def main():
    print(f"Loading {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    daily = resample(df, "D")[["timestamp", "close", "spread"]].reset_index(drop=True)
    print(f"  {len(daily):,} daily bars")

    daily["ym"] = daily["timestamp"].dt.to_period("M")
    daily["rank_in_month"] = daily.groupby("ym").cumcount()
    daily["days_in_month"] = daily.groupby("ym")["ym"].transform("size")
    is_last_day_of_month = daily["rank_in_month"] == (daily["days_in_month"] - 1)
    is_first_n_days = daily["rank_in_month"] < FIRST_N_DAYS

    # A day is TOM if it's the last trading day of ITS OWN month, or one of the first N trading
    # days of ITS OWN month (this correctly captures month-end-day + next month's first N days,
    # since consecutive rows naturally span the month boundary).
    daily["is_tom"] = is_last_day_of_month | is_first_n_days

    daily["daily_return"] = daily["close"].diff()
    daily["entry_spread"] = daily["spread"]
    daily["exit_spread"] = daily["spread"].shift(-1)

    valid = daily.dropna(subset=["daily_return"]).reset_index(drop=True)
    tom = valid[valid["is_tom"]]
    non_tom = valid[~valid["is_tom"]]
    print(f"  TOM days: {len(tom):,}   non-TOM days: {len(non_tom):,}")

    print("\n" + "=" * 70)
    print("GATE 1 -- difference(mean TOM return, mean non-TOM return) -- two-sided, sign not presupposed")
    print("=" * 70)
    diff_result = block_bootstrap_difference(
        tom["daily_return"].tolist(), non_tom["daily_return"].tolist(),
        block_size_a=3, block_size_b=3, n_bootstrap=2000, seed=0,
    )
    print(f"  n_TOM={len(tom)}  n_nonTOM={len(non_tom)}  diff={diff_result.point_estimate:+.4f}  "
          f"CI=[{diff_result.ci_low:+.4f}, {diff_result.ci_high:+.4f}]  p={diff_result.p_value:.4f}  "
          f"significant={diff_result.significant_at_05}")
    print(f"  mean TOM return={tom['daily_return'].mean():+.4f}  mean non-TOM return={non_tom['daily_return'].mean():+.4f}")

    decision = "FALSIFIED"
    reason = f"Gate 1 p={diff_result.p_value:.4f} >= 0.05"

    if diff_result.significant_at_05:
        print("\n" + "=" * 70)
        print("GATE 2 -- implied trading rule on TOM days")
        print("=" * 70)
        direction = np.sign(diff_result.point_estimate)
        signed_tom_return = direction * tom["daily_return"]
        gate2_result = block_bootstrap_mean(signed_tom_return.tolist(), block_size=3, n_bootstrap=2000, seed=0)
        print(f"  direction={'LONG on TOM days' if direction > 0 else 'SHORT on TOM days'}")
        print(f"  n={gate2_result.n_observations}  mean={gate2_result.point_estimate:+.4f}  "
              f"CI=[{gate2_result.ci_low:+.4f}, {gate2_result.ci_high:+.4f}]  p={gate2_result.p_value:.4f}")

        tom_valid_cost = tom.dropna(subset=["exit_spread"])
        best_case = np.array([
            round_trip_spread_cost_points(e, x)
            for e, x in zip(tom_valid_cost["entry_spread"], tom_valid_cost["exit_spread"])
        ])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_worst_case_cost = float(worst_case.mean())
        print(f"  mean worst-case round-trip cost (TOM days) = {mean_worst_case_cost:.4f} points")
        print(f"  Exceeds cost? {gate2_result.point_estimate > mean_worst_case_cost}")

        if gate2_result.point_estimate > mean_worst_case_cost:
            decision = "CATEGORY C (statistically real AND cost-net tradable)"
            reason = f"Gate 1 p={diff_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.4f} exceeds cost {mean_worst_case_cost:.4f}"
        else:
            decision = "CATEGORY B (statistically real, NOT cost-net tradable)"
            reason = f"Gate 1 p={diff_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.4f} does not exceed cost {mean_worst_case_cost:.4f}"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H9_turn_of_month",
        description="Turn-of-month (last trading day + first 3 of next month) vs non-TOM daily return difference",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "first_n_days": FIRST_N_DAYS},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=diff_result.n_observations,
        sharpe_ratio=None,
        return_series=tom["daily_return"].tolist(),
        return_series_horizon="1_day",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
