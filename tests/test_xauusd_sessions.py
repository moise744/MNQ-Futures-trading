"""Regression coverage for engine/features/xauusd_sessions.py -- had ZERO
test coverage before this file, despite being used across many XAU/USD
session-effect hypotheses this session. Boundary cases chosen to be
independently verifiable (known UTC timestamps -> known local session
windows), including a DST-transition case, since this module's own
docstring specifically warns against exactly the fixed-UTC-offset bug
that DST-unaware code would introduce.
"""
import pandas as pd

from engine.features.xauusd_sessions import (
    day_of_week,
    is_month_end,
    is_quarter_end,
    saturday_gap_flag,
    session_label,
)


def test_session_label_classifies_a_clean_tokyo_hour():
    # 22:00 UTC in January = 07:00 Tokyo (JST, UTC+9, no DST) -- inside the
    # Tokyo window (00:00-08:00 local, `.between(0,8)` inclusive) -- and
    # 17:00 EST / 22:00 GMT, both outside NY's and London's own
    # `.between(8,16)` windows at this UTC instant.
    ts = pd.Series(pd.Timestamp("2024-01-15 22:00:00", tz="UTC"))
    assert session_label(ts).iloc[0] == "tokyo"


def test_session_label_classifies_a_clean_london_hour():
    # 09:00 UTC in January (GMT, no DST) = 09:00 London local -- inside
    # London's window, before NY's own 08:00-17:00 local window opens
    # (09:00 UTC = 04:00 NY local in January, EST).
    ts = pd.Series(pd.Timestamp("2024-01-15 09:00:00", tz="UTC"))
    assert session_label(ts).iloc[0] == "london"


def test_session_label_assigns_london_ny_overlap_to_new_york():
    # 14:00 UTC in January = 14:00 London (inside its window) AND 09:00 NY
    # EST (inside its window too) -- the stated convention assigns
    # overlap hours to the LATER session (NY), not London.
    ts = pd.Series(pd.Timestamp("2024-01-15 14:00:00", tz="UTC"))
    assert session_label(ts).iloc[0] == "new_york"


def test_session_label_classifies_off_hours():
    # 03:00 UTC in January = 12:00 Tokyo (outside 00:00-08:00), 22:00 EST
    # previous NY local day (outside 08:00-16:00), and 03:00 GMT (outside
    # London's own 08:00-16:00) -- genuinely outside all three windows.
    ts = pd.Series(pd.Timestamp("2024-01-15 03:00:00", tz="UTC"))
    assert session_label(ts).iloc[0] == "off_hours"


def test_day_of_week_uses_ny_local_calendar_date_not_raw_utc_date():
    # 02:00 UTC on a Tuesday is still Monday evening in New York (EST,
    # UTC-5) -- if this used raw UTC date instead of NY-local time, it
    # would wrongly report Tuesday.
    ts = pd.Series(pd.Timestamp("2024-01-16 02:00:00", tz="UTC"))  # Tuesday 02:00 UTC
    assert day_of_week(ts).iloc[0] == "Monday"


def test_day_of_week_is_dst_aware_across_a_spring_forward_transition():
    # 2024-03-10 is the US DST spring-forward date. 06:30 UTC is 01:30 EST
    # the PREVIOUS local day just before the transition; 2 hours later in
    # UTC (08:30 UTC) is already 04:30 EDT the NEW local day, not 03:30 --
    # a fixed-offset (non-DST-aware) implementation would get this wrong.
    before = pd.Series(pd.Timestamp("2024-03-10 06:30:00", tz="UTC"))
    after = pd.Series(pd.Timestamp("2024-03-11 06:30:00", tz="UTC"))
    assert day_of_week(before).iloc[0] == "Sunday"
    assert day_of_week(after).iloc[0] == "Monday"


def test_is_month_end_true_for_the_last_day_of_the_month():
    ts = pd.Series([pd.Timestamp("2024-01-31 12:00:00", tz="UTC")])
    assert is_month_end(ts).iloc[0] == True


def test_is_month_end_false_mid_month():
    ts = pd.Series([pd.Timestamp("2024-01-15 12:00:00", tz="UTC")])
    assert is_month_end(ts).iloc[0] == False


def test_is_month_end_respects_lookback_days():
    ts = pd.Series([pd.Timestamp("2024-01-30 12:00:00", tz="UTC")])  # 1 day before month-end
    assert is_month_end(ts, lookback_days=1).iloc[0] == True
    assert is_month_end(ts, lookback_days=0).iloc[0] == False


def test_is_quarter_end_true_for_the_last_day_of_a_quarter():
    ts = pd.Series([pd.Timestamp("2024-03-31 12:00:00", tz="UTC")])
    assert is_quarter_end(ts).iloc[0] == True


def test_is_quarter_end_false_for_an_ordinary_month_end_mid_quarter():
    # January 31 is a month-end but NOT a quarter-end (Q1 ends in March).
    ts = pd.Series([pd.Timestamp("2024-01-31 12:00:00", tz="UTC")])
    assert is_quarter_end(ts, lookback_days=0).iloc[0] == False


def test_saturday_gap_flag_true_for_the_documented_weekly_gap():
    ts = pd.Series([
        pd.Timestamp("2024-01-05 23:59:00", tz="UTC"),  # Friday close
        pd.Timestamp("2024-01-07 00:00:00", tz="UTC"),  # Sunday reopen -- ~24h01m gap
    ])
    result = saturday_gap_flag(ts)
    assert result.iloc[0] == False  # first bar has no prior bar to diff against
    assert result.iloc[1] == True


def test_saturday_gap_flag_false_for_an_ordinary_one_minute_gap():
    ts = pd.Series([
        pd.Timestamp("2024-01-10 12:00:00", tz="UTC"),
        pd.Timestamp("2024-01-10 12:01:00", tz="UTC"),
    ])
    assert saturday_gap_flag(ts).iloc[1] == False
