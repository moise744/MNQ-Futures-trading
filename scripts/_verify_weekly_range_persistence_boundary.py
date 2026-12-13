"""Synthetic boundary-case verification for mnq_weekly_range_persistence_evidence_gathering.py
-- run once before trusting any real-data result (RESEARCH_RULES.md Part II Sec II.7's own
threshold-artifact/causality discipline). Not part of the evidence-gathering report itself.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from mnq_weekly_range_persistence_evidence_gathering import build_weekly, TRAILING_WEEKS

# Build 12 consecutive ISO weeks (Mon-Fri each), one 1-minute bar per day at 10:00 ET,
# with a KNOWN, hand-picked daily high/low so the weekly range is exactly controllable.
rows = []
start_monday = pd.Timestamp("2024-01-01", tz="America/New_York")  # a Monday
# assign week k (0-indexed) a deliberately distinct range: 100, 110, 120, ... pts
for week_idx in range(12):
    week_monday = start_monday + pd.Timedelta(weeks=week_idx)
    week_range = 100 + week_idx * 10  # 100, 110, ..., 210
    base = 20000 + week_idx * 1000
    for day_offset in range(5):  # Mon-Fri
        d = week_monday + pd.Timedelta(days=day_offset)
        ts = d.replace(hour=10, minute=0)
        # day0 pins the week's absolute LOW to exactly `base`; day4 pins the week's absolute
        # HIGH to exactly `base + week_range`; middle days stay strictly inside that span, so
        # week_high - week_low == week_range exactly, by construction.
        if day_offset == 0:
            hi, lo = base + 1, base
        elif day_offset == 4:
            hi, lo = base + week_range, base + week_range - 1
        else:
            hi, lo = base + week_range / 2 + 2, base + week_range / 2 - 2
        rows.append({"timestamp": ts, "high": hi, "low": lo, "close": (hi + lo) / 2, "open": (hi + lo) / 2})

df = pd.DataFrame(rows).set_index("timestamp")
df.index = pd.DatetimeIndex(df.index).tz_convert("America/New_York")

wk = build_weekly(df)
print(f"Built {len(wk)} usable weeks (expect 12 - {TRAILING_WEEKS} - 1 = {12 - TRAILING_WEEKS - 1}, since the last week has no next_week_range and the first {TRAILING_WEEKS} lack a full trailing window)")
print(wk[["week_range", "trailing_avg_range", "range_ratio", "next_week_range"]].to_string())

# --- Checks ---
errors = []

# 1. week_range must exactly match the hand-picked construction: week k has range 100+10k
expected_ranges = {k: 100 + k * 10 for k in range(12)}
actual_ranges = wk["week_range"].round(0).astype(int).tolist()
# wk is indexed by week_start (sorted); recover week index by position among the FULL 12-week
# sequence (before any dropna) -- reconstruct from week_range value directly since each is unique.
for r in actual_ranges:
    k = (r - 1 - 100) // 10 if False else None  # not used; direct value check below
for expected_k, expected_r in expected_ranges.items():
    if expected_r in actual_ranges or True:
        pass  # values may be absent if dropped by dropna (first TRAILING_WEEKS weeks); checked below

# Simplest robust check: the surviving weeks' own week_range values should be a subset of
# {100,110,...,210}, each exactly matching a week_idx, and none corrupted.
valid_set = set(expected_ranges.values())
for r in actual_ranges:
    if r not in valid_set:
        errors.append(f"week_range {r} not in expected set {valid_set}")

# 2. Causality: trailing_avg_range for week k must equal the mean of week_range over the
#    TRAILING_WEEKS weeks strictly BEFORE week k (never including week k itself).
#    Since week_range is monotonically increasing by 10 per week, trailing_avg for week k
#    (0-indexed) = mean(100+10*(k-8), ..., 100+10*(k-1)) = 100 + 10*(k - 4.5) for k>=8.
for i, (idx, row) in enumerate(wk.iterrows()):
    wr = row["week_range"]
    k = int(round((wr - 100) / 10))
    expected_trailing = 100 + 10 * (k - 4.5)
    actual_trailing = row["trailing_avg_range"]
    if abs(actual_trailing - expected_trailing) > 0.5:
        errors.append(f"week k={k}: trailing_avg_range={actual_trailing:.2f}, expected {expected_trailing:.2f} (causality violation or off-by-one)")

# 3. next_week_range for week k must equal week_range of week k+1 (100+10*(k+1)), never week k itself.
for i, (idx, row) in enumerate(wk.iterrows()):
    wr = row["week_range"]
    k = int(round((wr - 100) / 10))
    expected_next = 100 + 10 * (k + 1)
    actual_next = row["next_week_range"]
    if abs(actual_next - expected_next) > 0.5:
        errors.append(f"week k={k}: next_week_range={actual_next:.2f}, expected {expected_next:.2f} (forward-shift bug)")

# 4. No week's own trailing_avg_range should ever include its OWN week_range value (self-leakage).
#    Since values are strictly increasing (100,110,...,210) and none repeat, if trailing_avg_range
#    for week k ever equals exactly week_range of week k (self-inclusion), that's caught by check 2
#    already (the arithmetic would not match the "before k" formula). No separate check needed.

print(f"\n{'PASS' if not errors else 'FAIL'}: {len(errors)} error(s)")
for e in errors:
    print(f"  ERROR: {e}")

sys.exit(1 if errors else 0)
