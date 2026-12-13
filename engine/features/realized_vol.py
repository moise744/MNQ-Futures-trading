"""Session-level realized volatility from 1-minute bars.

Built specifically to address a concrete, documented information-loss
concern raised in `reports/PHASE5_ML2_AGGREGATION_EVALUATION_AND_PROPOSAL.md`:
Hypothesis ML1's volatility features used close-to-close DAILY log returns,
which cannot see intraday activity on a day that closes near where it
opened despite large intrabar swings -- a well-established distinction in
the volatility-estimation literature (Andersen & Bollerslev-style realized
variance), not a novel claim. Realized volatility -- the sum of squared
1-minute log returns within a session -- captures genuine intrabar
activity that a single close-to-close return discards.

Reuses `engine.features.session_vwap.session_id` for session boundaries
(the same Phase-2-audited 23:00 UTC CME reopen convention already used
throughout this project's intraday work), per RESEARCH_RULES.md 0.11's "do not
rebuild what already works."
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.session_vwap import session_id


def session_realized_volatility(minute_close: pd.Series) -> pd.Series:
    """One realized-volatility value per session: sqrt(sum of squared
    1-minute log returns within that session). Indexed by session id (a
    `datetime.date`), matching the convention `engine.corpus`-derived daily
    bars use for their own index after `pd.to_datetime`. The first bar of
    each session has no preceding same-session bar to form a return from,
    so it contributes nothing to that session's sum (consistent with how a
    session's first log return is undefined, not fabricated as zero
    activity)."""
    log_ret = np.log(minute_close).diff()
    sid = session_id(minute_close.index)
    # A log return at the FIRST bar of a session spans the previous session's last bar to this
    # session's first bar -- it must not be attributed to either session's own realized vol (it is
    # not genuine intrabar activity, it is the overnight/inter-session gap). Drop it explicitly.
    first_bar_of_session = sid.ne(sid.shift(1))
    log_ret = log_ret.where(~first_bar_of_session, np.nan)

    squared = (log_ret ** 2).groupby(sid).sum()
    result = np.sqrt(squared)
    result.index = pd.to_datetime(result.index)
    return result
