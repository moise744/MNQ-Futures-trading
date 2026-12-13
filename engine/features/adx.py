"""Average Directional Index (ADX), Wilder's original formulation.

A standard, well-known trend-strength indicator (Welles Wilder, 1978) --
implemented here as general-purpose infrastructure because Phase 5
Hypothesis D (`PHASE5_HYPOTHESIS_D_PREREGISTRATION.md`) needs it and other
already-logged candidates (the "trend-gate" regime-filter family,
`PHASE1_KNOWLEDGE_MAP.md` candidate #125) may reuse it later. This is an
industry-standard formula being implemented once, correctly, not a
hypothesis-specific fitted computation -- no parameter here is tuned to
any result.
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def wilder_smooth(series: pd.Series, period: int) -> pd.Series:
    """Wilder's smoothing: the first value is the simple sum of the first
    `period` observations; each subsequent value is
    prev - prev/period + current."""
    values = series.to_numpy(dtype=float)
    out = np.full(len(values), np.nan)
    if len(values) < period:
        return pd.Series(out, index=series.index)
    out[period - 1] = np.nansum(values[:period])
    for i in range(period, len(values)):
        out[i] = out[i - 1] - out[i - 1] / period + values[i]
    return pd.Series(out, index=series.index)


def adx(high: pd.Series, low: pd.Series, close: pd.Series, period: int = 14) -> pd.Series:
    """Wilder's ADX. Returns a series aligned to the input index.

    **Corrected 2026-08-02** (found while writing `tests/test_adx.py`,
    verified empirically before trusting it): the first `period-1` values
    are NaN, NOT `~2*period` as this docstring previously (incorrectly)
    claimed. The double-smoothing warmup does not compound into two full
    `period`-length NaN runs, because (a) `pd.DataFrame.max(axis=1)`
    defaults to `skipna=True`, so the first bar's true range is not NaN
    even though `high - prev_close` and `low - prev_close` are (only
    `high - low` survives, which is enough); and (b) the +DM/-DM
    `np.where` conditions evaluate any NaN comparison as False, so the
    first bar's +DM/-DM are 0.0, not NaN. TR/+DM/-DM are therefore never
    NaN from bar 0, so `wilder_smooth`'s own single `period-1`-bar warmup
    is the only source of leading NaNs in the final output, applied once,
    not twice. Does not change any already-computed Hypothesis D result
    (D's own script never inspected or relied on the exact NaN count)."""
    prev_close = close.shift(1)
    tr = pd.concat([
        high - low,
        (high - prev_close).abs(),
        (low - prev_close).abs(),
    ], axis=1).max(axis=1)

    up_move = high.diff()
    down_move = -low.diff()
    plus_dm = pd.Series(np.where((up_move > down_move) & (up_move > 0), up_move, 0.0), index=high.index)
    minus_dm = pd.Series(np.where((down_move > up_move) & (down_move > 0), down_move, 0.0), index=high.index)

    smoothed_tr = wilder_smooth(tr, period)
    smoothed_plus_dm = wilder_smooth(plus_dm, period)
    smoothed_minus_dm = wilder_smooth(minus_dm, period)

    plus_di = 100 * smoothed_plus_dm / smoothed_tr
    minus_di = 100 * smoothed_minus_dm / smoothed_tr
    dx = 100 * (plus_di - minus_di).abs() / (plus_di + minus_di)

    return wilder_smooth(dx, period) / period  # Wilder-smoothed sum -> average
