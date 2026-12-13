"""XAU/USD session, day-of-week, and calendar utilities (Phase 3, XAU/USD track).

Deliberately NOT a reuse of `engine/features/session_vwap.py`'s `session_id`
-- that function hardcodes a fixed 23:00:00 UTC boundary, justified there
specifically as CME's own documented daily-maintenance-break reopen
instant (a fact about the MNQ/CME corpus, not about XAU/USD). Spot gold has
no exchange maintenance break at all (RESEARCH_RULES.md 0.3), so a fixed-UTC-offset
session boundary would be exactly the "hard-coded offset" RESEARCH_RULES.md 0.3
explicitly warns against -- these functions use proper DST-aware timezone
conversion instead (`zoneinfo`, via `engine.xauusd_corpus.to_session_time`).

Session windows below are standard, widely-cited FX/metals trading-session
conventions (Tokyo/Asian, London, New York), stated as a reasonable
starting definition -- not themselves a validated finding. A hypothesis
that depends on the exact boundary should treat it as a stated, documented
choice (RESEARCH_RULES.md 0.7's pre-registration discipline), not an unexamined
default.
"""
from __future__ import annotations

import pandas as pd

from engine.xauusd_corpus import to_session_time


def session_label(timestamp_utc: pd.Series) -> pd.Series:
    """Assigns one of {'tokyo', 'london', 'new_york', 'off_hours'} to each
    UTC timestamp, based on local wall-clock time in the relevant
    session's own timezone (DST-aware). Overlap hours (e.g. London/NY
    overlap) are assigned to the LATER session in this simple scheme --
    a stated, documented convention, not a hidden default; a hypothesis
    needing explicit overlap-window treatment should build it separately
    rather than assume this label captures it."""
    tokyo_local = to_session_time(pd.DataFrame({"timestamp": timestamp_utc}), "Asia/Tokyo")
    london_local = to_session_time(pd.DataFrame({"timestamp": timestamp_utc}), "Europe/London")
    ny_local = to_session_time(pd.DataFrame({"timestamp": timestamp_utc}), "America/New_York")

    is_tokyo = tokyo_local.dt.hour.between(0, 8)      # ~Tokyo 00:00-09:00 local
    is_london = london_local.dt.hour.between(8, 16)    # ~London 08:00-17:00 local
    is_ny = ny_local.dt.hour.between(8, 16)             # ~NY 08:00-17:00 local

    label = pd.Series("off_hours", index=timestamp_utc.index)
    label[is_tokyo] = "tokyo"
    label[is_london] = "london"
    label[is_ny] = "new_york"  # NY assigned last -> wins London/NY overlap, per the stated convention above
    return label


def day_of_week(timestamp_utc: pd.Series, tz: str = "America/New_York") -> pd.Series:
    """Day-of-week name (Monday..Sunday), in the given session timezone
    (default America/New_York, DST-aware) rather than raw UTC -- a
    day-of-week claim should use the timezone a trader would actually
    experience as 'the day', not an arbitrary UTC-calendar-date split."""
    local = to_session_time(pd.DataFrame({"timestamp": timestamp_utc}), tz)
    return local.dt.day_name()


def is_month_end(timestamp_utc: pd.Series, lookback_days: int = 1) -> pd.Series:
    """True for bars within `lookback_days` calendar days of the last
    trading day of the month (inclusive), for month-end rebalancing-flow
    research (XAU/USD Phase 1 candidate #17)."""
    dates = timestamp_utc.dt.normalize()
    month_end_date = dates + pd.offsets.MonthEnd(0)
    return (month_end_date - dates).dt.days <= lookback_days


def is_quarter_end(timestamp_utc: pd.Series, lookback_days: int = 1) -> pd.Series:
    """Same as `is_month_end`, for calendar quarter-end."""
    dates = timestamp_utc.dt.normalize()
    quarter_end_date = dates + pd.offsets.QuarterEnd(0)
    return (quarter_end_date - dates).dt.days <= lookback_days


def saturday_gap_flag(timestamp_utc: pd.Series) -> pd.Series:
    """True for the single bar immediately following the corpus's one
    verified weekly gap (Fri 23:59 UTC -> Sun 00:00 UTC, XAU/USD Phase 2
    audit) -- useful for any hypothesis that needs to exclude or
    specifically study the weekly-reopen bar rather than treat it as an
    ordinary consecutive-minute observation."""
    prior = timestamp_utc.shift(1)
    gap_minutes = (timestamp_utc - prior).dt.total_seconds() / 60
    return gap_minutes > 60
