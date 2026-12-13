"""XAU/USD Phase 5 -- Hypothesis H18 (ADX-filtered breakout continuation)
test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H18_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.adx import adx
from engine.features.significance import block_bootstrap_difference, block_bootstrap_mean
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
LOOKBACK_DAYS = 20
ADX_PERIOD = 15
ADX_THRESHOLD = 20.0
HOLD_DAYS = 10
WORST_CASE_INFLATION = 1.0


def main():
    print(f"Loading {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    daily = resample(df, "D")[["timestamp", "open", "high", "low", "close", "spread"]].reset_index(drop=True)
    print(f"  {len(daily):,} daily bars")

    daily["adx"] = adx(daily["high"], daily["low"], daily["close"], period=ADX_PERIOD)
    daily["adx_prior"] = daily["adx"].shift(1)  # strictly causal: regime measured BEFORE the breakout day

    rolling_high = daily["close"].shift(1).rolling(LOOKBACK_DAYS).max()
    rolling_low = daily["close"].shift(1).rolling(LOOKBACK_DAYS).min()
    is_new_high = daily["close"] > rolling_high
    is_new_low = daily["close"] < rolling_low

    daily["side"] = 0
    daily.loc[is_new_high, "side"] = 1
    daily.loc[is_new_low, "side"] = -1

    daily["fwd_close"] = daily["close"].shift(-HOLD_DAYS)
    daily["exit_spread"] = daily["spread"].shift(-HOLD_DAYS)
    daily["signed_forward_return"] = daily["side"] * (daily["fwd_close"] - daily["close"])

    signals = daily[(daily["side"] != 0) & daily["adx_prior"].notna() & daily["signed_forward_return"].notna()].copy()
    print(f"  Total breakout signals (both directions): {len(signals):,}")

    low_adx = signals[signals["adx_prior"] < ADX_THRESHOLD]
    high_adx = signals[signals["adx_prior"] >= ADX_THRESHOLD]
    print(f"  Low-ADX (<{ADX_THRESHOLD}) breakout group: n={len(low_adx):,}")
    print(f"  High-ADX (>={ADX_THRESHOLD}) breakout group: n={len(high_adx):,}")

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY) -- difference(low-ADX breakout return, high-ADX breakout return) -- requires p<0.05 AND positive")
    print("=" * 70)
    diff_result = block_bootstrap_difference(
        low_adx["signed_forward_return"].tolist(), high_adx["signed_forward_return"].tolist(),
        block_size_a=3, block_size_b=3, n_bootstrap=2000, seed=0,
    )
    print(f"  mean low-ADX={low_adx['signed_forward_return'].mean():+.4f}  "
          f"mean high-ADX={high_adx['signed_forward_return'].mean():+.4f}")
    print(f"  diff={diff_result.point_estimate:+.4f}  CI=[{diff_result.ci_low:+.4f}, {diff_result.ci_high:+.4f}]  "
          f"p={diff_result.p_value:.4f}")

    gate1_pass = diff_result.significant_at_05 and diff_result.point_estimate > 0
    if not diff_result.significant_at_05:
        decision, reason = "FALSIFIED", f"p={diff_result.p_value:.4f} >= 0.05"
    elif diff_result.point_estimate <= 0:
        decision, reason = "FALSIFIED (wrong-signed)", \
            f"p={diff_result.p_value:.4f} < 0.05 but diff={diff_result.point_estimate:+.4f} is NOT positive"
    else:
        print("\n" + "=" * 70)
        print("GATE 2 -- low-ADX group cost-net check")
        print("=" * 70)
        gate2_result = block_bootstrap_mean(low_adx["signed_forward_return"].tolist(), block_size=3, n_bootstrap=2000, seed=0)
        print(f"  n={gate2_result.n_observations}  mean={gate2_result.point_estimate:+.4f}  p={gate2_result.p_value:.4f}")

        best_case = np.array([
            round_trip_spread_cost_points(e, x) for e, x in zip(low_adx["spread"], low_adx["exit_spread"])
        ])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_cost = float(worst_case.mean())
        print(f"  mean worst-case round-trip cost = {mean_cost:.4f}")
        print(f"  Exceeds cost? {gate2_result.point_estimate > mean_cost}")

        if gate2_result.point_estimate > mean_cost:
            decision, reason = "CATEGORY C", f"p={diff_result.p_value:.4f}, low-ADX mean {gate2_result.point_estimate:.4f} exceeds cost {mean_cost:.4f}"
        else:
            decision, reason = "CATEGORY B", f"p={diff_result.p_value:.4f}, low-ADX mean {gate2_result.point_estimate:.4f} does not exceed cost {mean_cost:.4f}"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H18_adx_filtered_breakout_continuation",
        description="20-day breakout continuation, low-ADX(15)<20 vs high-ADX>=20 precondition contrast, 10-day hold (books-corpus-sourced claim)",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "lookback_days": LOOKBACK_DAYS,
                     "adx_period": ADX_PERIOD, "adx_threshold": ADX_THRESHOLD, "hold_days": HOLD_DAYS},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=diff_result.n_observations,
        sharpe_ratio=None,
        return_series=low_adx["signed_forward_return"].tolist(),
        return_series_horizon="10_day",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
