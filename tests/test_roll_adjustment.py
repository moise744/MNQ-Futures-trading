import pandas as pd

from engine.features.roll_adjustment import (
    RollEvent,
    apply_backward_adjustment,
    compute_roll_gaps,
    find_roll_dates,
)


def test_find_roll_dates_detects_symbol_changes_only():
    schedule = {"2024-01-01": "MNQH4", "2024-01-02": "MNQH4", "2024-01-03": "MNQM4", "2024-01-04": "MNQM4"}
    rolls = find_roll_dates(schedule)
    assert rolls == [("2024-01-03", "MNQH4", "MNQM4")]


def test_compute_roll_gaps_uses_closest_bars_to_the_boundary():
    idx = pd.DatetimeIndex([
        "2024-01-02 10:00:00", "2024-01-02 12:00:00",  # outgoing contract, prev day
        "2024-01-03 09:00:00", "2024-01-03 11:00:00",  # incoming contract, roll day
    ], tz="UTC")
    df = pd.DataFrame({
        "symbol": ["MNQH4", "MNQH4", "MNQM4", "MNQM4"],
        "close": [100.0, 102.0, 105.0, 107.0],
    }, index=idx)
    schedule = {"2024-01-02": "MNQH4", "2024-01-03": "MNQM4"}
    events = compute_roll_gaps(df, schedule)
    assert len(events) == 1
    # outgoing = LAST bar of the prior day (102.0), incoming = FIRST bar of the roll day (105.0)
    assert events[0].gap == 3.0
    assert events[0].outgoing_symbol == "MNQH4"
    assert events[0].incoming_symbol == "MNQM4"


def test_compute_roll_gaps_skips_a_roll_with_no_bars_at_the_boundary():
    idx = pd.DatetimeIndex(["2024-01-03 09:00:00"], tz="UTC")
    df = pd.DataFrame({"symbol": ["MNQM4"], "close": [105.0]}, index=idx)
    schedule = {"2024-01-02": "MNQH4", "2024-01-03": "MNQM4"}
    events = compute_roll_gaps(df, schedule)  # no MNQH4 bars at all -- must not guess
    assert events == []


def test_backward_adjustment_single_roll_shifts_only_the_earlier_segment():
    idx = pd.DatetimeIndex(["2024-01-01", "2024-01-02", "2024-01-03", "2024-01-04"], tz="UTC")
    series = pd.Series([100.0, 101.0, 200.0, 201.0], index=idx)
    events = [RollEvent(date="2024-01-03", outgoing_symbol="A", incoming_symbol="B", gap=99.0)]
    adjusted = apply_backward_adjustment(series, events)
    # Everything before the roll shifted by the gap so it meets the incoming contract's level;
    # everything at/after the roll is untouched (backward adjustment anchors the present).
    assert adjusted.tolist() == [199.0, 200.0, 200.0, 201.0]


def test_backward_adjustment_two_rolls_does_not_double_count_the_earliest_segment():
    """Regression test for a real bug found and fixed during Phase 2: a naive
    cumulative running-mask implementation double-counted gaps for the
    segment before the FIRST of two+ rolls. The correct result uses
    non-overlapping per-segment suffix sums."""
    idx = pd.DatetimeIndex(["2024-01-01", "2024-01-02", "2024-01-03", "2024-01-04", "2024-01-05"], tz="UTC")
    series = pd.Series([100.0, 100.0, 200.0, 200.0, 300.0], index=idx)
    events = [
        RollEvent(date="2024-01-03", outgoing_symbol="A", incoming_symbol="B", gap=100.0),
        RollEvent(date="2024-01-05", outgoing_symbol="B", incoming_symbol="C", gap=100.0),
    ]
    adjusted = apply_backward_adjustment(series, events)
    # Segment before roll 1 (2024-01-01/02) must be shifted by the SUM of BOTH later
    # gaps (100+100=200), not just the first roll's own gap and not double-counted.
    assert adjusted.loc["2024-01-01"] == 300.0
    assert adjusted.loc["2024-01-02"] == 300.0
    # Segment between the two rolls (2024-01-03/04) shifted by only the second gap (100).
    assert adjusted.loc["2024-01-03"] == 300.0
    assert adjusted.loc["2024-01-04"] == 300.0
    # Segment at/after the final roll is untouched.
    assert adjusted.loc["2024-01-05"] == 300.0
    # The whole series must now be continuous (no jump at either roll date).
    assert adjusted.diff().dropna().eq(0.0).all()
