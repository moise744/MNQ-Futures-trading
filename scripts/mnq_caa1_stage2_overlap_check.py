"""Stage 2 follow-up: event-overlap / concurrent-exposure check for
MNQ_CAA1. The position-sizing analysis (v22.17) implicitly assumed "1
contract per signal" evaluated in isolation. This script checks whether
that assumption is realistic -- i.e., whether two absorption-test events
(e.g. a resistance test and a support test on the same day, or the same
level tested twice) can ever fall close enough in time that their own
15-minute holding periods overlap, which would mean a real trader could
be holding MORE than one concurrent MNQ_CAA1 position at once. This
matters for both position sizing (required capital scales with peak
concurrent exposure, not average) and for a residual concern about the
independence assumption behind this program's own "bets" convention
(Part I Sec 14).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.corpus import load_continuous_front_month
from mnq_absorption_near_objective_level_evidence_gathering import (
    HIGH_VOLUME_TERCILE,
    compute_vol_ratio,
    find_absorption_tests,
)
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    to_rth,
)

HORIZON_MIN = 15
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    def get_events(start, end):
        raw_block = rth[(rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())]
        vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
        marked = find_absorption_tests(raw_block, vol_thresh)
        return marked[marked["test_dir"] != 0]

    for start, end, label in [(DEV_START, DEV_END, "DEVELOPMENT"), (VAL_START, VAL_END, "VALIDATION")]:
        events = get_events(start, end).sort_index()
        timestamps = events.index.to_list()
        directions = events["test_dir"].to_list()

        overlaps = 0
        same_day_pairs = 0
        opposite_direction_overlaps = 0
        for i in range(1, len(timestamps)):
            gap_min = (timestamps[i] - timestamps[i - 1]).total_seconds() / 60
            same_day = timestamps[i].date() == timestamps[i - 1].date()
            if same_day and gap_min < HORIZON_MIN:
                overlaps += 1
                if directions[i] != directions[i - 1]:
                    opposite_direction_overlaps += 1
            if same_day and gap_min < 390:  # same RTH session
                same_day_pairs += 1

        print(f"\n{'='*78}\n{label}\n{'='*78}")
        print(f"  n events: {len(events):,}")
        print(f"  Consecutive-event pairs on the same day: {same_day_pairs:,}")
        print(f"  Pairs whose {HORIZON_MIN}-min holding periods OVERLAP (gap < {HORIZON_MIN}min, same day): "
              f"{overlaps:,} ({100*overlaps/max(len(events)-1,1):.2f}% of consecutive pairs)")
        print(f"  ...of which opposite-direction (one long + one short concurrently): {opposite_direction_overlaps:,}")

    print(f"\n{'='*78}\nConclusion")
    print("=" * 78)
    print("If overlap counts are non-trivial, the 'implied capital for 1 contract per signal' figure in")
    print("v22.17 understates true peak capital requirements (concurrent positions require proportionally")
    print("more capital, or a hard rule limiting to one open MNQ_CAA1 position at a time).")


if __name__ == "__main__":
    main()
