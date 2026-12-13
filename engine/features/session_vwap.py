"""Session-reset cumulative VWAP for 1-minute OHLCV bars (Phase 5, Hypothesis L).

Genuinely new to this project -- no prior hypothesis has needed a session
boundary. The boundary is anchored to Phase 2's own already-audited finding
(`reports/PHASE2_OHLCV_CORPUS_AUDIT.md` Section 3): the daily maintenance-
break gap in this corpus ends exactly at 23:00:00 UTC, CME's documented
reopen instant. A new session is therefore defined as starting at each
23:00:00 UTC bar. This reuses an established, evidenced fact rather than
introducing a new timezone assumption.
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def session_id(index: pd.DatetimeIndex) -> pd.Series:
    """Assigns a session id (the UTC date on which the session STARTS) to
    each timestamp, with sessions rolling over at 23:00:00 UTC. A bar at or
    after 23:00 UTC on day D belongs to the session that starts on day D; a
    bar before 23:00 UTC on day D belongs to the session that started on
    day D-1."""
    shifted = index - pd.Timedelta(hours=23)
    return pd.Series(shifted.date, index=index)


def session_cumulative_vwap(high: pd.Series, low: pd.Series, close: pd.Series,
                             volume: pd.Series) -> pd.Series:
    """Cumulative typical-price VWAP, resetting at each session boundary.
    Causal by construction (only uses bars up to and including the current
    one within the same session)."""
    typical = (high + low + close) / 3.0
    sid = session_id(close.index)
    pv = typical * volume
    cum_pv = pv.groupby(sid).cumsum()
    cum_vol = volume.groupby(sid).cumsum()
    return cum_pv / cum_vol
