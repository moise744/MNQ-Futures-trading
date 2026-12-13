"""Backward (Panama) roll adjustment for the OHLCV front-month series.

AFML Ch.2's `rollGaps` method (`PHASE1_KNOWLEDGE_MAP.md` research-opportunity
log item #2): at each contract roll, compute the gap between the outgoing
and incoming contract's price at the same instant, and subtract the
cumulative gap from every price before that roll -- producing a single
continuous series with no artificial jump at roll dates, while preserving
real returns. Must operate on raw (unadjusted) prices for the *rolled*
series to avoid going negative (AFML's own documented caveat, carried
forward from Phase 1) -- so this returns an adjustment to apply to prices,
not a replacement return series.

Uses `engine.instruments.resolve_front_month_schedule_ohlcv`'s output
(a date -> raw symbol schedule) to find roll dates, then reads the actual
bar closest to each roll boundary for both the outgoing and incoming
contract to compute the gap -- this is the first consumer of that schedule
for something other than validation (PHASE2_OHLCV_CORPUS_AUDIT.md Section 10).
"""
from __future__ import annotations

from dataclasses import dataclass

import pandas as pd


@dataclass(frozen=True)
class RollEvent:
    date: str            # first date the new front-month symbol takes over
    outgoing_symbol: str
    incoming_symbol: str
    gap: float            # incoming_price - outgoing_price at the roll instant


def find_roll_dates(schedule: dict[str, str]) -> list[tuple[str, str, str]]:
    """(date, outgoing_symbol, incoming_symbol) for every date the front-month
    schedule's symbol changes from the previous trading day."""
    dates = sorted(schedule)
    rolls = []
    for prev, cur in zip(dates, dates[1:]):
        if schedule[prev] != schedule[cur]:
            rolls.append((cur, schedule[prev], schedule[cur]))
    return rolls


def compute_roll_gaps(
    full_df: pd.DataFrame,
    schedule: dict[str, str],
) -> list[RollEvent]:
    """`full_df` must contain ALL outright symbols (not yet filtered to
    front-month), indexed by ts_event, with a `symbol` and `close` column
    -- i.e. the raw per-month DataFrames concatenated, before front-month
    filtering. For each roll date, the gap is (incoming contract's close on
    its first bar of that date) - (outgoing contract's close on its last
    bar of the immediately preceding date) -- a close-to-close gap
    bracketing the actual roll instant, since both contracts don't
    necessarily trade at the exact same minute.
    """
    rolls = find_roll_dates(schedule)
    events = []
    for date_str, out_sym, in_sym in rolls:
        d = pd.Timestamp(date_str, tz="UTC")
        prev_day_mask = (full_df.index.date.astype(str) < date_str) & (full_df["symbol"] == out_sym)
        cur_day_mask = (full_df.index.date.astype(str) == date_str) & (full_df["symbol"] == in_sym)
        out_slice = full_df.loc[prev_day_mask]
        in_slice = full_df.loc[cur_day_mask]
        if out_slice.empty or in_slice.empty:
            continue  # thin contract with no bars right at the boundary -- skip, don't guess
        outgoing_close = out_slice.sort_index()["close"].iloc[-1]
        incoming_close = in_slice.sort_index()["close"].iloc[0]
        events.append(RollEvent(
            date=date_str, outgoing_symbol=out_sym, incoming_symbol=in_sym,
            gap=float(incoming_close - outgoing_close),
        ))
    return events


def apply_backward_adjustment(front_month_series: pd.Series, roll_events: list[RollEvent]) -> pd.Series:
    """Subtract the cumulative sum of all LATER roll gaps from every price
    before each roll, so the whole series is continuous (no jump at any
    roll date) while today's price (the most recent segment) is left
    exactly as observed -- the standard backward/Panama adjustment
    convention. Operates on raw price levels, not returns (per AFML's own
    caveat: adjusting in returns space and reconstructing levels can drive
    the series negative for a long enough history; direct level adjustment
    cannot go negative as long as gaps are small relative to price, true
    for MNQ's own roll gaps -- checked, see PHASE2_FFD_CORWINSCHULTZ_REGIME
    report)."""
    adjusted = front_month_series.copy()
    sorted_events = sorted(roll_events, key=lambda e: e.date)  # ascending chronological

    # suffix_sums[i] = sum of gaps at roll i, i+1, ..., last -- the total shift needed
    # for any price in the segment immediately preceding roll i (and after roll i-1).
    # Computed as non-overlapping per-segment sums (NOT a running total re-applied to
    # a growing "everything before" mask -- that double-counts already-adjusted rows
    # from an earlier pass; caught and fixed during initial implementation review).
    n = len(sorted_events)
    suffix_sums = [0.0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suffix_sums[i] = suffix_sums[i + 1] + sorted_events[i].gap

    for i, event in enumerate(sorted_events):
        roll_ts = pd.Timestamp(event.date, tz="UTC")
        if i > 0:
            prev_ts = pd.Timestamp(sorted_events[i - 1].date, tz="UTC")
            mask = (adjusted.index >= prev_ts) & (adjusted.index < roll_ts)
        else:
            mask = adjusted.index < roll_ts
        adjusted.loc[mask] = adjusted.loc[mask] + suffix_sums[i]
    # Rows at/after the final roll date are left unchanged (the current, most recent
    # segment -- backward adjustment shifts history to meet the present, not vice versa).
    return adjusted
