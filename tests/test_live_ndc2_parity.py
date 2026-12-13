"""engine/live_ndc2.py must flag exactly the research rule's days (same mask as scripts/nextday_capitulation_family.py) on 2021 data, plus unit checks."""
import sys
from datetime import date
from pathlib import Path
import numpy as np, pandas as pd, pytest
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from engine.live_ndc2 import ndc2_signal, net_usd


def test_units():
    assert ndc2_signal([100.0, 99.0], [1.0]) is False           # not enough history
    rr = [10.0] * 19 + [13.0]                                   # mean 10.15 -> 1.2x = 12.18 <= 13
    assert ndc2_signal([100.0] * 20 + [99.0], rr) is True
    assert ndc2_signal([100.0] * 20 + [101.0], rr) is False     # up day
    assert net_usd(100.0, 130.0) == (30.0 - 1.5) * 2.0


def test_matches_research_mask_2021():
    try:
        from engine.corpus import load_continuous_front_month
        from scripts.hs_daytrading_family import rth_days
        days = rth_days(load_continuous_front_month(start=date(2021, 1, 1), end=date(2021, 12, 31)))
    except Exception as ex:
        pytest.skip("minute data unavailable: %r" % (ex,))
    ds = sorted(days); cl = [days[d].close.iloc[-1] for d in ds]; rg = [days[d].high.max() - days[d].low.min() for d in ds]
    T = pd.DataFrame({"c": cl, "rng": rg}, index=ds); T["atr"] = T.rng.rolling(20).mean()
    ref = ((T.c < T.c.shift(1)) & (T.rng >= 1.2 * T.atr)).fillna(False)
    got = [ndc2_signal(cl[:i + 1], rg[:i + 1]) for i in range(len(ds))]
    assert list(ref.values) == got and sum(got) > 10
