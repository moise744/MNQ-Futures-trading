"""Budget-free characterization (RESEARCH_RULES.md 0.14/0.20) -- does the SIZE of
the initial overshoot past the prior day's own RTH high/low (how far the
touch bar's own close ends up beyond the level, in the continuation
direction, at the moment of the touch itself) predict a stronger or
weaker subsequent continuation -- mirroring the already-established
magnitude-tercile logic used for H_ZZZZZ (which found its own smallest
tercile carried NO edge at all). NOT a new hypothesis test, NOT logged
against the MNQ variant budget, does NOT modify H_CCCCCC's own frozen
30-minute raw-edge construction.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.prior_day_high_low_reversion_evidence_gathering import build_daily_levels, find_first_touches

FULL_START = date(2020, 1, 1)
FULL_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)


def compute_overshoot(rth: pd.DataFrame, touches: pd.DataFrame) -> pd.DataFrame:
    """For each touch event, the touch bar's own close relative to the
    touch price, in the continuation direction -- a proxy for the initial
    break's own conviction."""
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
        # aligned_move already stored in touches (rejection-direction convention) -- flip to continuation.
        continuation_move = -touch["aligned_move"]
        rows.append({"date": d, "level_type": touch["level_type"], "overshoot": overshoot,
                     "continuation_move": continuation_move})
    return pd.DataFrame(rows)


def main():
    print("Loading MNQ full 2020-2024 RTH bars...")
    rth = build_rth_bars(FULL_START, FULL_END)
    daily = build_daily_levels(rth)
    touches = find_first_touches(rth, daily)
    print(f"n = {len(touches)} touch events")

    overshoot_df = compute_overshoot(rth, touches)
    print(f"n = {len(overshoot_df)} events with computed overshoot")

    print(f"\n{'='*90}\nCorrelation(overshoot magnitude, 30-min continuation move)\n{'='*90}")
    r, p = stats.pearsonr(overshoot_df["overshoot"], overshoot_df["continuation_move"])
    print(f"  r={r:+.4f}  p={p:.4g}")

    print(f"\n{'='*90}\nTercile breakdown (pre-specified, natural question -- NOT a threshold search)\n{'='*90}")
    terciles = pd.qcut(overshoot_df["overshoot"], 3, labels=["small overshoot", "medium overshoot", "large overshoot"])
    for label in ["small overshoot", "medium overshoot", "large overshoot"]:
        sub = overshoot_df[terciles == label]
        t, p_t = stats.ttest_1samp(sub["continuation_move"], 0)
        print(f"  {label:>16} (n={len(sub)}): mean continuation={sub['continuation_move'].mean():+.3f}pt  "
              f"p={p_t:.4f}  win%={100*(sub['continuation_move']>0).mean():.1f}%")

    print(f"\n{'='*90}\nEven a NEGATIVE overshoot (touch bar closes back BELOW/inside the level) -- does it still continue?\n{'='*90}")
    negative_overshoot = overshoot_df[overshoot_df["overshoot"] <= 0]
    positive_overshoot = overshoot_df[overshoot_df["overshoot"] > 0]
    if len(negative_overshoot) >= 10:
        t, p_t = stats.ttest_1samp(negative_overshoot["continuation_move"], 0)
        print(f"  overshoot<=0 (n={len(negative_overshoot)}): mean={negative_overshoot['continuation_move'].mean():+.3f}pt  p={p_t:.4f}")
    if len(positive_overshoot) >= 10:
        t, p_t = stats.ttest_1samp(positive_overshoot["continuation_move"], 0)
        print(f"  overshoot>0  (n={len(positive_overshoot)}): mean={positive_overshoot['continuation_move'].mean():+.3f}pt  p={p_t:.4f}")

    print(f"\n{'='*90}\nDev-block-only tercile check (matches what a future formal trial would freeze thresholds on)\n{'='*90}")
    dev_only = overshoot_df[overshoot_df["date"] <= DEV_END]
    dev_terciles = pd.qcut(dev_only["overshoot"], 3, labels=["small", "medium", "large"])
    for label in ["small", "medium", "large"]:
        sub = dev_only[dev_terciles == label]
        t, p_t = stats.ttest_1samp(sub["continuation_move"], 0)
        print(f"  {label:>8} (n={len(sub)}): mean={sub['continuation_move'].mean():+.3f}pt  p={p_t:.4f}")


if __name__ == "__main__":
    main()
