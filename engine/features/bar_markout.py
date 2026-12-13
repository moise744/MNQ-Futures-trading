"""Bar-level forward-return ("markout") computation for OHLCV-1m mechanism
testing (Phase 5).

Distinct from `engine/features/markout.py`, which is MBO-event/book-driven
(nanosecond horizons, mid-price read from a live order book) -- that
machinery has no OHLCV analogue at bar resolution (there is no book to read
a mid-price from). This module is the OHLCV-bar-native equivalent:
horizons are in BARS, not nanoseconds, and the reference price is bar
close.

**Deliberately shaped to be compatible with
`engine.features.significance.ordered_values_for_horizon`** (which expects
`.fill_ts` and `.results` on each pooled object) and therefore with
`block_bootstrap_mean` / `block_bootstrap_difference` /
`block_bootstrap_correlation` directly -- no new significance-testing code
needed, per RESEARCH_RULES.md 0.11's "do not rebuild what already works."

This is execution-model-agnostic on purpose: it measures whether price
moves in a signal's favor over the following N bars, independent of any
specific fill assumption. Phase 7 (execution-method research) has not
happened yet, so this is deliberately NOT a backtest with realistic
fills/costs -- it answers the narrower, earlier question Phase 5 actually
needs answered first: does this signal have any forward-looking
information content at all.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import pandas as pd


@dataclass
class BarMarkout:
    fill_ts: pd.Timestamp            # the signal bar's timestamp (name matches PendingMarkout for reuse)
    fill_price: float                 # the signal bar's close -- the reference price
    side: int                         # +1 long, -1 short
    results: dict[str, float | None] = field(default_factory=dict)


def compute_bar_markouts(
    signal_index: pd.DatetimeIndex,
    side: pd.Series,
    close: pd.Series,
    horizons_bars: dict[str, int],
) -> list[BarMarkout]:
    """For every signal timestamp in `signal_index`, compute the signed
    forward return (positive = favorable to the signal's own side) at each
    horizon in `horizons_bars`, using bar close as the reference price
    throughout. `close` must be the same continuous series the signal was
    computed from (e.g. `engine.corpus.load_continuous_front_month`'s
    output), so bar positions are unambiguous.

    A horizon extending past the end of `close`'s available data yields
    None for that entry (right-censored), never a fabricated value -- the
    same discipline `engine.features.markout.count_by_horizon` already
    enforces for the MBO case, kept identical here.
    """
    close_arr = close.to_numpy()
    idx_pos = {ts: i for i, ts in enumerate(close.index)}
    out: list[BarMarkout] = []
    for ts in signal_index:
        i = idx_pos.get(ts)
        if i is None:
            continue
        s = int(side.loc[ts])
        entry_price = float(close_arr[i])
        pm = BarMarkout(fill_ts=ts, fill_price=entry_price, side=s)
        for label, h in horizons_bars.items():
            j = i + h
            pm.results[label] = float((close_arr[j] - entry_price) * s) if j < len(close_arr) else None
        out.append(pm)
    return out
