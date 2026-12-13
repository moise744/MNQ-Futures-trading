"""Triple-barrier labeling (AFML Ch.3), genuinely new to this project.

Every prior Phase 5 hypothesis (A-L) used simple fixed-horizon forward
markouts (`engine/features/bar_markout.py`). This is the base-case (no
primary/meta-labeling model) triple-barrier method AFML itself describes
before introducing meta-labeling: for each candidate event, walk forward
until price first touches an upper barrier, a lower barrier, or a maximum
holding period (vertical barrier) elapses -- whichever comes first -- and
label accordingly. This gives genuine, side-agnostic directional labels
(does price rise, fall, or go nowhere within the holding window) without
requiring a primary model to define "side," per AFML's own base-case
description (Ch.3, "The Triple-Barrier Method").

Barriers are defined in LOG-RETURN space (a multiple of a volatility
estimate), not fixed points, so the barrier width scales with prevailing
volatility rather than assuming one fixed distance across every regime in
the 2020-2023 development block (which spans the COVID crash through calm
2023 conditions).
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class TripleBarrierLabel:
    event_ts: pd.Timestamp
    label: int | None            # +1 upper touched first, -1 lower touched first, 0 vertical barrier
                                  # reached with neither touched, None if right-censored (insufficient
                                  # future data to resolve -- never fabricated)
    touch_ts: pd.Timestamp | None
    realized_log_return: float | None   # log(close_at_touch / close_at_event), signed (not side-adjusted)
    horizon_bars: int            # bars from event to touch (or to the vertical barrier) -- the actual
                                  # per-event holding period, needed downstream for purge-width sizing
                                  # (varies per event, unlike every prior Phase 5 hypothesis's fixed horizon)


def triple_barrier_labels(
    high: pd.Series,
    low: pd.Series,
    close: pd.Series,
    event_index: pd.DatetimeIndex,
    vol: pd.Series,
    pt_mult: float,
    sl_mult: float,
    max_holding_bars: int,
) -> list[TripleBarrierLabel]:
    """`high`/`low`/`close` must be the same continuous, aligned series
    `vol` and `event_index` are drawn from (e.g.
    `engine.corpus.load_continuous_front_month`'s daily resample). Barrier
    touches are checked against each bar's HIGH (upper barrier) and LOW
    (lower barrier), not close-to-close -- checking close alone would
    systematically miss any intrabar touch that reverted before that bar's
    close, understating PT/SL detection and inflating the vertical-barrier
    rate (caught before writing tests, not after: an earlier version of
    this function checked close only). The realized return is still
    computed from CLOSE at the touching bar, for consistency with every
    other markout/return calculation in this project
    (`engine/features/bar_markout.py`) -- this function labels events, it
    does not simulate a fill price (`engine/features/fill_bracket.py`
    handles that separate question).

    `vol` is a volatility estimate (e.g. rolling std of daily log returns)
    known causally at each event -- the caller is responsible for ensuring
    `vol` uses no information from at/after the event bar itself (e.g. via
    `.shift(1)` before calling this function), since this function trusts
    whatever `vol` value it's given at the event position.
    """
    high_arr, low_arr, close_arr = high.to_numpy(), low.to_numpy(), close.to_numpy()
    idx_pos = {ts: i for i, ts in enumerate(close.index)}
    out: list[TripleBarrierLabel] = []

    for ts in event_index:
        i = idx_pos.get(ts)
        if i is None:
            continue
        v = vol.loc[ts]
        if pd.isna(v) or v <= 0:
            out.append(TripleBarrierLabel(ts, None, None, None, 0))
            continue

        p0 = close_arr[i]
        upper = p0 * np.exp(pt_mult * v)
        lower = p0 * np.exp(-sl_mult * v)

        last_reachable = min(i + max_holding_bars, len(close_arr) - 1)
        insufficient_data = (i + max_holding_bars) > (len(close_arr) - 1)

        label, touch_pos = None, None
        for j in range(i + 1, last_reachable + 1):
            hit_upper = high_arr[j] >= upper
            hit_lower = low_arr[j] <= lower
            if hit_upper and hit_lower:
                # Both barriers fell within the same bar's range -- genuinely ambiguous from OHLC
                # alone (cannot tell which was touched first within the bar), the same class of
                # limitation fill_bracket.py documents rather than silently resolving. Resolved here
                # by the conservative, stated convention: treat as vertical-barrier-equivalent
                # ambiguity and stop at this bar with whichever the CLOSE ended up favoring, logged
                # explicitly as a known limitation, not a hidden tie-break rule.
                label, touch_pos = (1 if close_arr[j] >= p0 else -1), j
                break
            if hit_upper:
                label, touch_pos = 1, j
                break
            if hit_lower:
                label, touch_pos = -1, j
                break

        if label is not None:
            touch_ts = close.index[touch_pos]
            out.append(TripleBarrierLabel(
                ts, label, touch_ts, float(np.log(close_arr[touch_pos] / p0)), touch_pos - i,
            ))
        elif insufficient_data:
            # Neither barrier touched AND we couldn't even reach the full max_holding_bars window --
            # right-censored, never fabricate a "0" label here (would silently misrepresent a
            # not-yet-resolved event as a confirmed "went nowhere" outcome).
            out.append(TripleBarrierLabel(ts, None, None, None, 0))
        else:
            # Reached the vertical barrier with genuinely enough data to know neither was touched.
            touch_ts = close.index[last_reachable]
            out.append(TripleBarrierLabel(
                ts, 0, touch_ts, float(np.log(close_arr[last_reachable] / p0)), last_reachable - i,
            ))

    return out
