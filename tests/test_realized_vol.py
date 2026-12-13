import numpy as np
import pandas as pd
import pytest

from engine.features.realized_vol import session_realized_volatility

# Sessions straddle the 23:00 UTC boundary (Phase-2-audited CME reopen), matching
# tests/test_session_vwap.py's own convention.


def test_matches_hand_computation_within_a_session():
    close = pd.Series([100.0, 101.0, 100.5, 200.0, 202.0, 201.0], index=pd.DatetimeIndex([
        "2023-06-01 22:57:00", "2023-06-01 22:58:00", "2023-06-01 22:59:00",
        "2023-06-01 23:00:00", "2023-06-01 23:01:00", "2023-06-01 23:02:00",
    ]))
    result = session_realized_volatility(close)

    r1 = np.log(101.0 / 100.0)
    r2 = np.log(100.5 / 101.0)
    r4 = np.log(202.0 / 200.0)
    r5 = np.log(201.0 / 202.0)
    expected_a = np.sqrt(r1**2 + r2**2)
    expected_b = np.sqrt(r4**2 + r5**2)

    assert result.iloc[0] == pytest.approx(expected_a, abs=1e-9)
    assert result.iloc[1] == pytest.approx(expected_b, abs=1e-9)


def test_the_inter_session_gap_return_is_excluded_from_both_sessions():
    """The critical, non-trivial correctness check: a huge price jump exactly at the
    session boundary (22:59 -> 23:00) must NOT be attributed to either session's realized
    vol -- it is an inter-session gap, not genuine intrabar activity."""
    close = pd.Series([100.0, 100.5, 100.2, 5000.0, 5001.0, 5000.5], index=pd.DatetimeIndex([
        "2023-06-01 22:57:00", "2023-06-01 22:58:00", "2023-06-01 22:59:00",
        "2023-06-01 23:00:00", "2023-06-01 23:01:00", "2023-06-01 23:02:00",
    ]))
    result = session_realized_volatility(close)
    # If the huge gap (100.2 -> 5000.0) leaked into session B's sum, its realized vol would be
    # enormous (log(5000/100.2) ~ 3.9, squared ~ 15.6) -- assert it stays tiny instead.
    assert result.iloc[1] < 0.01


def test_single_bar_session_gives_zero_not_nan_or_a_crash():
    close = pd.Series([100.0, 100.5, 100.2, 5000.0], index=pd.DatetimeIndex([
        "2023-06-01 22:57:00", "2023-06-01 22:58:00", "2023-06-01 22:59:00",
        "2023-06-01 23:00:00",  # session B has exactly one bar -- no intrabar return possible at all
    ]))
    result = session_realized_volatility(close)
    assert result.iloc[1] == 0.0


def test_result_indexed_by_session_start_date_matching_session_id_convention():
    close = pd.Series([100.0, 100.5, 100.2, 101.0], index=pd.DatetimeIndex([
        "2023-06-01 22:57:00", "2023-06-01 22:58:00", "2023-06-01 22:59:00",
        "2023-06-01 23:00:00",
    ]))
    result = session_realized_volatility(close)
    assert len(result) == 2
    assert result.index[0] < result.index[1]
