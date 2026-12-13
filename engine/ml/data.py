"""Two-era RTH session data for the ML program (RESEARCH_RULES.md §36.3).

Databento MNQ 2020-2025 (roll-adjusted) as 390-bar 09:30-15:59 NY arrays (o, h, l, c), key 'B'.
(The Dukascopy CFD era A was removed by owner decision v24.5.) Frozen-quote sessions (< 50 distinct closes,
v23.122 standing check) are dropped. Barriers and costs are expressed in basis points of a
reference price (the last era-B close), so a dollar risk on today's MNQ maps to the same
relative distance in every era.
"""
from __future__ import annotations

import sys
from functools import lru_cache

import numpy as np
import pandas as pd

MIN_DISTINCT_CLOSES = 50
POINT_VALUE = 2.0          # MNQ $ per point
COST_POINTS = 1.5          # round trip, RTH market orders (§20)


@lru_cache(maxsize=1)
def sessions() -> dict[str, dict[pd.Timestamp, np.ndarray]]:
    """DATABENTO ONLY (owner decision v24.5): MNQ RTH sessions 2020-2025 from the Databento corpus cache
    (`reports/_intraday_cache/rth_days.pkl`, built by scripts/build_rth_cache.py). The Dukascopy CFD "era A"
    is no longer loaded; ML-001..ML-004 used it and are historical record only."""
    import pickle
    sys.path.insert(0, 'scripts')
    from two_era_rule_library import to_sessions
    D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
    B = to_sessions(pd.concat([g for k, g in D.items() if 2020 <= k.year <= 2025]).sort_index(), ['open', 'high', 'low', 'close'])
    return {'B': {d: a for d, a in B.items() if len(np.unique(a[3])) >= MIN_DISTINCT_CLOSES}}


def reference_price() -> float:
    B = sessions()['B']
    return float(B[max(B)][3, -1])


def risk_to_bp(risk_usd: float, micros: int = 1, p_ref: float | None = None) -> float:
    """Stop distance in bp of price for a dollar risk on `micros` MNQ micros at the reference price."""
    p = reference_price() if p_ref is None else p_ref
    return risk_usd / (POINT_VALUE * micros) / p * 1e4


def cost_bp(p_ref: float | None = None) -> float:
    p = reference_price() if p_ref is None else p_ref
    return COST_POINTS / p * 1e4


def _cboe(path: str) -> pd.Series:
    x = pd.read_csv(path)
    x['DATE'] = pd.to_datetime(x['DATE'], format='%m/%d/%Y')
    return x.set_index('DATE')['CLOSE'].astype(float).sort_index()


_LIVE = False
_FILES = {'vxn': 'data/cboe/VXN_History.csv', 'vix': 'data/cboe/VIX_History.csv',
          'vix3m': 'data/cboe/VIX3M_History.csv', 'cor3m': 'data/cboe_corr/COR3M.csv'}


def use_live_files(flag: bool = True) -> None:
    """Forward/live use: read the `<file>_live.csv` copies refreshed from CBOE (same history, later dates).
    Research runs keep the saved files (reproducibility)."""
    global _LIVE
    _LIVE = flag
    daily_layers.cache_clear()


@lru_cache(maxsize=1)
def daily_layers() -> pd.DataFrame:
    """Daily CBOE closes. A close dated D is first known after D's session (§5), so callers must
    use only rows dated strictly before the trading day (`prior_daily`)."""
    path = lambda f: f.replace('.csv', '_live.csv') if _LIVE else f
    df = pd.DataFrame({k: _cboe(path(f)) for k, f in _FILES.items()})
    return df.sort_index()


def prior_daily(day: pd.Timestamp) -> pd.Series | None:
    D = daily_layers()
    prev = D.loc[:day - pd.Timedelta(days=1)]
    return None if prev.empty else prev.iloc[-1]
