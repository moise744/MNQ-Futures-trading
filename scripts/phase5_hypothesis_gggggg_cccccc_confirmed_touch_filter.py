"""Phase 5 -- Hypothesis GGGGGG: H_CCCCCC's own signal, filtered to
CONFIRMED touches -- the touch bar's own close ends up beyond the level
(overshoot > 0), in the continuation direction. Implements EXACTLY the
frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_GGGGGG_PREREGISTRATION.md`. Nothing here may
be adjusted based on the validation-block result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.prior_day_high_low_reversion_evidence_gathering import (
    _self_test as level_self_test, build_daily_levels, find_first_touches,
)

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)


def compute_confirmed_subset(rth: pd.DataFrame, touches: pd.DataFrame) -> pd.DataFrame:
    """Restrict touches to those where the SAME touch bar's own close ends
    up beyond the level (overshoot > 0), in the continuation direction.
    Returns the continuation-positive-convention target alongside."""
    rows = []
    for _, touch in touches.iterrows():
        d = touch["date"]
        day_bars = rth[rth["trading_date"] == d].sort_values("ny_time").reset_index(drop=True)
        touch_bar = int(touch["touch_bar"])
        if touch_bar >= len(day_bars):
            continue
        direction = 1.0 if touch["level_type"] == "resistance" else -1.0
        touch_close = day_bars.iloc[touch_bar]["close"]
        overshoot = direction * (touch_close - touch["touch_price"])
        if overshoot <= 0:
            continue
        continuation_move = -touch["aligned_move"]  # flip from rejection- to continuation-positive convention
        rows.append({"date": d, "level_type": touch["level_type"], "overshoot": overshoot,
                     "continuation_move": continuation_move})
    return pd.DataFrame(rows)


def _self_test():
    """Synthetic boundary-case check, run BEFORE any real data is touched
    (RESEARCH_RULES.md 0.7): a confirmed touch (closes beyond the level) is kept;
    an unconfirmed touch (closes back at/inside the level) is excluded."""
    d = date(2024, 1, 2)
    rows = []
    for m in range(9 * 60 + 30, 16 * 60 + 1):
        hh, mm = divmod(m, 60)
        rows.append({"trading_date": d, "ny_time": pd.Timestamp(2024, 1, 2, hh, mm).time(),
                     "open": 100.0, "high": 100.5, "low": 99.5, "close": 100.0})
    day_bars = pd.DataFrame(rows).reset_index(drop=True)
    # Bar 10: resistance touch at 100 -- confirmed (closes at 102, beyond the level). Continue up over
    # the next 30 minutes.
    day_bars.loc[10, ["high", "low", "close"]] = [102.5, 99.5, 102.0]
    for i in range(11, 41):
        day_bars.loc[i, ["high", "low", "close"]] = [110.5, 109.5, 110.0]
    # Bar 100: resistance touch at 100 -- UNCONFIRMED (closes back at 99.5, inside/at the level).
    day_bars.loc[100, ["high", "low", "close"]] = [100.5, 99.0, 99.5]
    for i in range(101, 131):
        day_bars.loc[i, ["high", "low", "close"]] = [110.5, 109.5, 110.0]  # even though it also ran up

    touches = pd.DataFrame({"date": [d, d], "level_type": ["resistance", "resistance"],
                             "touch_bar": [10, 100], "touch_price": [100.0, 100.0],
                             "aligned_move": [-10.0, -10.0]})  # rejection-convention placeholder, unused here
    confirmed = compute_confirmed_subset(day_bars, touches)
    assert len(confirmed) == 1, f"expected exactly 1 confirmed touch, got {len(confirmed)}"
    assert confirmed.iloc[0]["overshoot"] > 0
    print("Self-test passed: confirmed-vs-unconfirmed touch filtering behaves correctly on synthetic data.")


def run_gate(start: date, end: date, label: str):
    rth = build_rth_bars(start, end)
    daily = build_daily_levels(rth)
    touches = find_first_touches(rth, daily)
    confirmed = compute_confirmed_subset(rth, touches)
    n = len(confirmed)
    if n < 10:
        print(f"  n = {n}: too few confirmed touches to test meaningfully.")
        return confirmed, None, False

    mean_move = confirmed["continuation_move"].mean()
    t_stat, p_val = stats.ttest_1samp(confirmed["continuation_move"], 0)
    passed = (mean_move > 0) and (p_val < 0.05)
    print(f"  n = {n}")
    print(f"  mean continuation_move = {mean_move:+.4f}pt  p={p_val:.4f}")
    print(f"  {label} (mean>0 AND p<0.05): {'PASS' if passed else 'FAIL'}")
    return confirmed, (mean_move, p_val), passed


def main():
    level_self_test()
    _self_test()

    print(f"\n{'='*90}\nGATE 1 -- DEV BLOCK (already examined during Discovery)\n{'='*90}")
    dev_confirmed, dev_stats, gate1_pass = run_gate(DEV_START, DEV_END, "Gate 1")

    valid_confirmed = None
    gate2_pass = False
    if gate1_pass:
        print(f"\n{'='*90}\nGATE 2 -- VALIDATION BLOCK (2024, genuinely blind)\n{'='*90}")
        valid_confirmed, valid_stats, gate2_pass = run_gate(VALID_START, VALID_END, "Gate 2")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*90}\nDECISION: {decision}\n{'='*90}")

    dev_series = dev_confirmed["continuation_move"].tolist() if dev_confirmed is not None and len(dev_confirmed) else []
    valid_series = (valid_confirmed["continuation_move"].tolist()
                    if valid_confirmed is not None and len(valid_confirmed) else None)
    logged_series = valid_series if valid_series is not None else dev_series
    n_bets = len(dev_series) if valid_series is None else len(dev_series) + len(valid_series)

    trial = log_trial(
        hypothesis_id="H_GGGGGG_cccccc_confirmed_touch_filter_mnq",
        description="H_CCCCCC's own signal (first touch of the prior trading day's own RTH high/low), "
                    "filtered to CONFIRMED touches -- the same touch bar's own close ends up beyond the "
                    "level (overshoot>0), in the continuation direction. Discovered via a budget-free "
                    "overshoot-magnitude characterization finding the strongest correlation in this "
                    "project's history (r=+0.68, p=1.9e-172) and a decisive tercile split (small/medium "
                    "overshoot: no edge; large: +91.92pt at 85% win). Predicted POSITIVE.",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "overshoot_threshold": 0.0},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="30_minute",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
