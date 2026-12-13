"""Stage 2 follow-up: concurrent-exposure/overlap check on XAUUSD_ARLB1,
matching the diligence pattern already applied to MNQ_CAA1 (v22.18) and
MNQ_SMBR1 (v22.96). A sweep-line over the full chronologically-sorted
event stream, tracking simultaneously open LONG and SHORT (fade-
direction) positions given the fixed 60-minute holding period.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.xauusd_corpus import load_range
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled, find_breakouts

HORIZON = 60
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(labeled: pd.DataFrame, start: str, end: str, label: str):
    block = labeled[(labeled.index >= pd.Timestamp(start, tz="UTC")) & (labeled.index <= pd.Timestamp(end, tz="UTC"))]
    marked = find_breakouts(block)
    events = marked[marked["break_dir"] != 0].copy()
    events["fade_dir"] = -events["break_dir"]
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
    print(f"  pairwise overlaps: {total_overlaps:,} total ({100*total_overlaps/n:.1f}% of events), "
          f"{overlap_same:,} same-direction, {overlap_opp:,} opposite-direction")
    print(f"  max concurrent LONG: {max_long}, max concurrent SHORT: {max_short}, "
          f"max TOTAL open (both directions): {max_total}")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)

    run_block(labeled, DEV_START, DEV_END, "DEVELOPMENT")
    run_block(labeled, VAL_START, VAL_END, "VALIDATION")


if __name__ == "__main__":
    main()
