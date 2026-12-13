"""Stage 2 follow-up: concurrent-exposure/overlap check on MNQ_SMBR1
(streak monotonic-body reversal), matching the diligence pattern
already applied to MNQ_CAA1 (v22.18) -- but with a materially different
result here given this candidate's own much higher event frequency
(~7-10/RTH day vs. MNQ_CAA1's own ~1.19/day).

Method: a sweep-line over the full chronologically-sorted event stream,
tracking how many LONG and SHORT (fade-direction) positions are
simultaneously open at any instant, given the fixed 15-minute holding
period. Reports both pairwise overlap statistics (as MNQ_CAA1's own
check did) and the genuine maximum concurrent same-direction stack size
(the correct basis for worst-case position sizing).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.corpus import load_continuous_front_month
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_smbr1_stage2_exit_comparison import HORIZON, get_events

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(rth: pd.DataFrame, start: str, end: str, label: str):
    events = get_events(rth, start, end).copy()
    events["fade_dir"] = -events["streak_dir"]
    times = events.index.to_list()
    dirs = events["fade_dir"].to_list()
    n = len(times)

    total_overlaps, overlap_same, overlap_opp = 0, 0, 0
    for i in range(n):
        j = i + 1
        while j < n and (times[j] - times[i]) <= pd.Timedelta(minutes=HORIZON):
            total_overlaps += 1
            if dirs[j] == dirs[i]:
                overlap_same += 1
            else:
                overlap_opp += 1
            j += 1

    long_open, short_open = [], []
    max_long, max_short, max_total = 0, 0, 0
    for i in range(n):
        t, d = times[i], dirs[i]
        exit_t = t + pd.Timedelta(minutes=HORIZON)
        long_open = [e for e in long_open if e > t]
        short_open = [e for e in short_open if e > t]
        (long_open if d == 1 else short_open).append(exit_t)
        max_long = max(max_long, len(long_open))
        max_short = max(max_short, len(short_open))
        max_total = max(max_total, len(long_open) + len(short_open))

    print(f"\n{label}: n_events={n:,}")
    print(f"  pairwise overlaps: {total_overlaps:,} total, {overlap_same:,} same-direction "
          f"({100*overlap_same/max(total_overlaps,1):.1f}%), {overlap_opp:,} opposite-direction "
          f"({100*overlap_opp/max(total_overlaps,1):.1f}%)")
    print(f"  max concurrent LONG: {max_long}, max concurrent SHORT: {max_short}, "
          f"max TOTAL open (both directions): {max_total}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, "DEVELOPMENT")
    run_block(rth, VAL_START, VAL_END, "VALIDATION")


if __name__ == "__main__":
    main()
