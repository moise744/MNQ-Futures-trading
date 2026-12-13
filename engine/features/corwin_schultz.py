"""Corwin-Schultz (2012) high-low bid-ask spread / volatility estimator.

AFML Ch.19 (`PHASE1_KNOWLEDGE_MAP.md` Convergence #14, candidate #55): a
closed-form spread estimator using only consecutive bars' High/Low ranges
-- no order-book or trade data required, so it applies directly to
`data/ohlcv-1m`'s existing columns with zero MBO dependency, the single
most readily actionable microstructural technique found across Phase 1.

Estimates can be negative for some bar pairs (a known, documented property
of the estimator, not a bug) -- floored to 0 here, the standard convention
from the original paper, since a negative "spread" has no meaningful
interpretation.

**LOOK-AHEAD WARNING, added after a real incident**: `corwin_schultz_spread(high, low)[i]` is computed from
bar i AND bar i+1 (via the internal `.shift(-1)`) -- correct and safe for DESCRIPTIVE, after-the-fact spread
estimation, but NOT safe to use directly as a live "as of bar i" trigger/feature, since it requires bar i+1's
own high/low, not yet known at bar i's close. A Discovery-stage evidence-gathering check
(`scripts/cs_spread_illiquidity_reversal_evidence_gathering.py`) used the raw output this way and produced an
extremely strong, clean-looking result (p<0.0001 at every horizon, strengthening in the extreme subset,
consistent across all 4 years) that completely vanished once corrected (`scripts/cs_spread_causal_corrected.py`)
-- the entire effect was leaked future information, not a real signal. **Any caller using this function's
output as a causal signal must shift the result forward by 1 first** (`corwin_schultz_spread(...).shift(1)`)
so the value used "at bar i" is the (i-1, i) pair estimate, fully resolved by bar i's own close.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

_K = 3 - 2 * np.sqrt(2)


def corwin_schultz_spread(high: pd.Series, low: pd.Series) -> pd.Series:
    """Estimated proportional bid-ask spread for each adjacent bar pair
    (t, t+1), indexed at t. `high`/`low` must be aligned, time-ordered
    bars of a single instrument (e.g. the front-month continuous series)."""
    h1, l1 = high, low
    h2, l2 = high.shift(-1), low.shift(-1)
    beta = np.log(h1 / l1) ** 2 + np.log(h2 / l2) ** 2
    h_max = np.maximum(h1, h2)
    l_min = np.minimum(l1, l2)
    gamma = np.log(h_max / l_min) ** 2
    alpha = (np.sqrt(2 * beta) - np.sqrt(beta)) / _K - np.sqrt(gamma / _K)
    spread = 2 * (np.exp(alpha) - 1) / (1 + np.exp(alpha))
    return spread.clip(lower=0)
