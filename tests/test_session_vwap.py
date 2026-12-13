import pandas as pd

from engine.features.session_vwap import session_cumulative_vwap, session_id

# Six bars straddling one 23:00 UTC boundary (Phase 2's audited CME reopen instant,
# reports/PHASE2_OHLCV_CORPUS_AUDIT.md Section 3): 22:58, 22:59 (session A), then
# 23:00, 23:01, 23:02, and next day's 22:59 (all session B).
IDX = pd.DatetimeIndex([
    "2023-06-01 22:58:00", "2023-06-01 22:59:00",
    "2023-06-01 23:00:00", "2023-06-01 23:01:00", "2023-06-01 23:02:00",
    "2023-06-02 22:59:00",
], tz="UTC")
HIGH = pd.Series([100.0, 101.0, 200.0, 202.0, 204.0, 210.0], index=IDX)
LOW = pd.Series([98.0, 99.0, 198.0, 200.0, 202.0, 208.0], index=IDX)
CLOSE = pd.Series([99.0, 100.0, 199.0, 201.0, 203.0, 209.0], index=IDX)
VOLUME = pd.Series([10.0, 10.0, 5.0, 5.0, 5.0, 5.0], index=IDX)


def test_session_boundary_falls_exactly_at_23_00_utc():
    sid = session_id(IDX)
    assert sid.iloc[0] == sid.iloc[1]          # 22:58 and 22:59 share a session
    assert sid.iloc[1] != sid.iloc[2]          # 22:59 -> 23:00 crosses the boundary
    assert sid.iloc[2] == sid.iloc[3] == sid.iloc[4] == sid.iloc[5]  # holds across a full day


def test_cumulative_vwap_matches_hand_computation_within_a_session():
    vwap = session_cumulative_vwap(HIGH, LOW, CLOSE, VOLUME)
    tp0 = (100.0 + 98.0 + 99.0) / 3.0
    tp1 = (101.0 + 99.0 + 100.0) / 3.0
    assert vwap.iloc[0] == tp0
    assert vwap.iloc[1] == (tp0 * 10.0 + tp1 * 10.0) / 20.0


def test_vwap_resets_at_a_new_session_rather_than_carrying_over_accumulation():
    vwap = session_cumulative_vwap(HIGH, LOW, CLOSE, VOLUME)
    tp2 = (200.0 + 198.0 + 199.0) / 3.0
    # The first bar of session B must equal its OWN typical price alone,
    # not include any of session A's accumulated sums.
    assert vwap.iloc[2] == tp2


def test_vwap_accumulates_correctly_across_a_full_day_within_one_session():
    vwap = session_cumulative_vwap(HIGH, LOW, CLOSE, VOLUME)
    tp2 = (200.0 + 198.0 + 199.0) / 3.0
    tp3 = (202.0 + 200.0 + 201.0) / 3.0
    tp4 = (204.0 + 202.0 + 203.0) / 3.0
    tp5 = (210.0 + 208.0 + 209.0) / 3.0
    expected_last = (tp2 * 5 + tp3 * 5 + tp4 * 5 + tp5 * 5) / (5 * 4)
    assert vwap.iloc[5] == expected_last
