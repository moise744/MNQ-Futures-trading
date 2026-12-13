"""XAU/USD Phase 5 -- Hypothesis H21 (weekend-gap continuation vs reversion)
test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H21_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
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
CONTINUATION_DAYS = 5
WORST_CASE_INFLATION = 1.0


def main():
    print(f"Loading {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    daily = resample(df, "D")[["timestamp", "close", "spread"]].reset_index(drop=True)
    print(f"  {len(daily):,} daily bars")

    day_gap = daily["timestamp"].diff().dt.days
    is_weekly_gap_reopen = day_gap >= 2  # skips at least the Saturday closure (Phase 2's own verified gap)
    reopen_positions = daily.index[is_weekly_gap_reopen].tolist()
    print(f"  Weekly-gap reopen points found: {len(reopen_positions):,}")

    rows = []
    for pos in reopen_positions:
        pre_gap_pos = pos - 1
        cont_pos = pos + CONTINUATION_DAYS
        if pre_gap_pos < 0 or cont_pos >= len(daily):
            continue
        gap_return = daily["close"].iloc[pos] - daily["close"].iloc[pre_gap_pos]
        continuation_return = daily["close"].iloc[cont_pos] - daily["close"].iloc[pos]
        rows.append({
            "reopen_date": daily["timestamp"].iloc[pos], "gap_return": gap_return,
            "continuation_return": continuation_return,
            "entry_spread": daily["spread"].iloc[pos], "exit_spread": daily["spread"].iloc[cont_pos],
        })
    events = pd.DataFrame(rows)
    print(f"  Valid (gap, continuation) pairs: {len(events):,}")

    print("\n" + "=" * 70)
    print("GATE 1 -- correlation(gap_return, continuation_return) -- two-sided, sign not presupposed")
    print("=" * 70)
    corr_result = block_bootstrap_correlation(
        events["gap_return"].tolist(), events["continuation_return"].tolist(),
        block_size=3, n_bootstrap=2000, seed=0,
    )
    print(f"  n={corr_result.n_observations}  r={corr_result.point_estimate:+.4f}  "
          f"CI=[{corr_result.ci_low:+.4f}, {corr_result.ci_high:+.4f}]  p={corr_result.p_value:.4f}")
    if corr_result.point_estimate > 0:
        print("  Sign: POSITIVE -> supports CONTINUATION")
    else:
        print("  Sign: NEGATIVE -> supports REVERSION")

    decision = "FALSIFIED"
    reason = f"Gate 1 p={corr_result.p_value:.4f} >= 0.05"

    if corr_result.significant_at_05:
        print("\n" + "=" * 70)
        print("GATE 2 -- implied trading rule")
        print("=" * 70)
        corr_sign = np.sign(corr_result.point_estimate)
        trade_side = corr_sign * np.sign(events["gap_return"])
        signed_return = trade_side * events["continuation_return"]
        gate2_result = block_bootstrap_mean(signed_return.tolist(), block_size=3, n_bootstrap=2000, seed=0)
        print(f"  n={gate2_result.n_observations}  mean={gate2_result.point_estimate:+.4f}  p={gate2_result.p_value:.4f}")

        best_case = np.array([
            round_trip_spread_cost_points(e, x) for e, x in zip(events["entry_spread"], events["exit_spread"])
        ])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_cost = float(worst_case.mean())
        print(f"  mean worst-case round-trip cost = {mean_cost:.4f}")
        print(f"  Exceeds cost? {gate2_result.point_estimate > mean_cost}")

        if gate2_result.point_estimate > mean_cost:
            decision, reason = "CATEGORY C", f"Gate 1 p={corr_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.4f} exceeds cost {mean_cost:.4f}"
        else:
            decision, reason = "CATEGORY B", f"Gate 1 p={corr_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.4f} does not exceed cost {mean_cost:.4f}"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H21_weekend_gap_continuation",
        description="Correlation between weekly-reopen gap return and next-5-day continuation return, sign not presupposed",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "continuation_days": CONTINUATION_DAYS},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=corr_result.n_observations,
        sharpe_ratio=None,
        return_series=events["continuation_return"].tolist(),
        return_series_horizon="5_day",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
