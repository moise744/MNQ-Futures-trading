"""Relative Strength Index (RSI), Wilder's original formulation (1978).

A standard, well-known momentum-oscillator indicator -- implemented here
as general-purpose infrastructure for Phase 5 Hypothesis O
(`PHASE5_HYPOTHESIS_O_PREREGISTRATION.md`), which needs a 5-minute-bar
RSI(14) derived causally from the owned 1-minute OHLCV corpus. Reuses
`engine.features.adx.wilder_smooth` directly (RESEARCH_RULES.md 0.11 -- do not
rebuild what already works), since RSI's gain/loss smoothing is the same
Wilder recursive-average technique ADX already implements correctly.

This is an industry-standard formula being implemented once, correctly,
not a hypothesis-specific fitted computation -- no parameter here is
tuned to any result.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.adx import wilder_smooth


def rsi(close: pd.Series, period: int = 14) -> pd.Series:
    """Wilder's RSI. Returns a series aligned to `close`'s index.

    First `period` values are NaN (the classic Wilder construction needs
    `period` real price deltas -- i.e. `period+1` closes -- before the
    first average gain/loss is defined) -- not fabricated.

    **Caught by this module's own boundary-case test before being trusted**
    (`tests/test_rsi.py`): `close.diff()` puts a real NaN at position 0
    (the first close has no prior close to compare against). Feeding that
    NaN straight into `wilder_smooth` (as `adx.py` does for its TR/DM,
    which are never NaN at bar 0 due to `max(..., skipna=True)`) would let
    `nansum` silently treat it as a 0-valued observation -- one short of
    the 14 real deltas the classic algorithm's first average is defined
    over, shifting the first valid value one bar early and corrupting it.
    Fixed by dropping that leading NaN before smoothing, then reindexing
    back so position 0 is correctly NaN again, not by changing
    `wilder_smooth` itself (which is correct for ADX's own NaN-free-at-bar-0
    TR/DM inputs; the mismatch was in how RSI was feeding it, not in the
    shared helper).
    """
    delta = close.diff()
    valid_delta = delta.iloc[1:]
    gain = valid_delta.clip(lower=0.0)
    loss = (-valid_delta).clip(lower=0.0)

    avg_gain = wilder_smooth(gain, period) / period
    avg_loss = wilder_smooth(loss, period) / period

    rs = avg_gain / avg_loss
    out = 100.0 - (100.0 / (1.0 + rs))
    # avg_loss == 0 and avg_gain > 0 -> RS = inf -> RSI = 100 (all gains, no losses in window).
    # avg_loss == 0 and avg_gain == 0 -> RS = NaN (0/0) -> RSI undefined; leave as NaN, do not fabricate.
    out = out.where(~((avg_loss == 0.0) & (avg_gain > 0.0)), 100.0)
    out = out.where(~((avg_loss == 0.0) & (avg_gain == 0.0)), np.nan)
    return out.reindex(close.index)


def resample_5min_causal(close_1min: pd.Series) -> pd.Series:
    """Resample a 1-minute close series (bar timestamp = interval OPEN, per
    `PHASE2_OHLCV_CORPUS_AUDIT.md` Section 3) into 5-minute bar closes,
    re-indexed to the timestamp at which each 5-minute bar's value first
    becomes causally knowable -- i.e. the label is shifted forward by one
    5-minute interval (bar labeled T covers [T, T+5min), so its close is
    not known until T+5min, the same instant the NEXT 1-minute bar opens).
    Callers must map signals back onto the 1-minute index using this
    shifted timestamp, never the raw resample label, to avoid look-ahead.
    """
    bars = close_1min.resample("5min", label="left", closed="left").last().dropna()
    bars.index = bars.index + pd.Timedelta(minutes=5)
    return bars
