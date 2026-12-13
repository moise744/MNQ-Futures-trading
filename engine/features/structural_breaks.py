"""Structural-break diagnostics on OHLCV bar series (AFML Ch.17).

Distinct from `engine/features/regime.py`, which implements the archived
v14.0 hypothesis register's MBO-event-driven microstructure regime
estimators (Kyle's lambda, R(h)-decay, etc.) -- this module operates on
bar-level (typically daily) OHLCV close series, the v15.0 primary data
granularity, and has no MBO dependency.

Two tools, both flagged in Phase 1 (`PHASE1_KNOWLEDGE_MAP.md` candidates
#46-48, Q17.1-Q17.2):

- **CUSUM filter**: O(T), cheap, standard event/break detector -- flags a
  timestamp whenever cumulative signed returns since the last flag exceed
  a threshold in either direction.
- **Rolling-window ADF**: a bounded, honestly-labeled approximation of
  AFML's full SADF (Supremum Augmented Dickey-Fuller). True SADF searches
  over ALL possible start points for every end point (O(T^2), a documented
  242-PFLOP cost at comparable full-series scale per AFML Ch.17 -- Phase 1
  candidate #48 explicitly flagged this as "not a near-term action item"
  without dedicated compute budgeting). A fixed-width rolling window ADF
  statistic is the same family of diagnostic (local stationarity/
  explosiveness) at O(T) cost, appropriate for this bounded Phase 2 check.
  **This is NOT the full SADF/QADF/CADF machinery** -- reported as exactly
  what it is, not oversold as the complete AFML Ch.17 toolkit.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from statsmodels.tsa.stattools import adfuller


def cusum_filter(returns: pd.Series, threshold: float) -> list:
    """Symmetric CUSUM filter: returns the timestamps where cumulative
    signed returns since the last reset exceed +/-threshold."""
    s_pos, s_neg = 0.0, 0.0
    events = []
    for ts, r in returns.items():
        s_pos = max(0.0, s_pos + r)
        s_neg = min(0.0, s_neg + r)
        if s_pos > threshold:
            events.append(ts)
            s_pos = 0.0
        elif s_neg < -threshold:
            events.append(ts)
            s_neg = 0.0
    return events


def cusum_filter_with_direction(returns: pd.Series, threshold: float) -> list[tuple]:
    """Same algorithm as `cusum_filter`, but also returns which branch
    triggered each event (+1 = S+ upside, -1 = S- downside) -- needed by
    Phase 5 hypotheses that condition a signal's direction on which side
    fired, not just detection timing (e.g. `PHASE5_HYPOTHESIS_B_
    PREREGISTRATION.md`'s continuation test). Kept as a separate function
    rather than changing `cusum_filter`'s return shape, to avoid silently
    breaking `PHASE2_FFD_CORWINSCHULTZ_REGIME.md`'s already-published
    analysis, which calls `cusum_filter` expecting a plain timestamp list."""
    s_pos, s_neg = 0.0, 0.0
    events = []
    for ts, r in returns.items():
        s_pos = max(0.0, s_pos + r)
        s_neg = min(0.0, s_neg + r)
        if s_pos > threshold:
            events.append((ts, 1))
            s_pos = 0.0
        elif s_neg < -threshold:
            events.append((ts, -1))
            s_neg = 0.0
    return events


def rolling_adf(log_price: pd.Series, window: int) -> pd.Series:
    """ADF t-statistic (no constant-trend augmentation beyond statsmodels'
    default 'c') computed over each trailing `window`-length slice of
    `log_price`, stepped one observation at a time. A less negative (or
    positive) statistic indicates weaker mean-reversion / more explosive,
    non-stationary local behavior -- the same diagnostic direction SADF
    uses, at a fraction of the compute cost and without the supremum
    search's added sensitivity to the exact start point chosen."""
    values = log_price.to_numpy(dtype=float)
    out = np.full(len(values), np.nan)
    for i in range(window, len(values) + 1):
        segment = values[i - window:i]
        try:
            stat = adfuller(segment, maxlag=1, regression="c", autolag=None)[0]
        except Exception:
            stat = np.nan
        out[i - 1] = stat
    return pd.Series(out, index=log_price.index)
