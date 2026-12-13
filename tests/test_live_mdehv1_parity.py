"""Parity for engine/live_mdehv1.py: fed the research daily RTH closes/volumes one bar at a time, the engine must emit exactly the causal event list
of scripts/mnq_mdehv1_causal_threshold_verification.py (same dates, same fade direction), and synthetic unit checks."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from engine.live_mdehv1 import MDEHV1Engine, net_usd


def test_no_signal_before_history_and_net_usd():
    e = MDEHV1Engine()
    rng = np.random.default_rng(1)
    px = 10000.0
    for i in range(200):
        px *= 1 + rng.normal(0, 0.01)
        assert e.on_daily_bar(pd.Timestamp("2020-01-01") + pd.Timedelta(days=i), px, 1e6 * (1 + rng.random())) is None
    assert abs(net_usd(100.0, 90.0, -1) - (10.0 - 1.5) * 2.0) < 1e-9


def test_engine_matches_causal_research_events():
    try:
        from engine.corpus import load_continuous_front_month
        from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
        from mnq_multiday_extreme_move_reversal_evidence_gathering import build_daily_closes, build_signal
        from mnq_multiday_extreme_move_volume_conditioning_evidence_gathering import build_daily_volume, build_volume_zscore
        rth = to_rth(load_continuous_front_month(roll_adjust=True))
    except Exception as ex:
        pytest.skip("MNQ minute data unavailable: %r" % (ex,))
    close = build_daily_closes(rth)
    vol = build_daily_volume(rth).reindex(close.index)
    sigdf = build_signal(close)
    vz = build_volume_zscore(build_daily_volume(rth))
    z = sigdf["z"]
    # research (vectorised) causal event list, same rule as the verification script
    zv = z.dropna()
    q10 = zv.expanding(250).quantile(0.10).shift(1)
    q90 = zv.expanding(250).quantile(0.90).shift(1)
    past, ref = [], {}
    for ts in zv.index:
        if pd.isna(q10.get(ts)) or pd.isna(vz.get(ts)):
            continue
        if zv[ts] <= q10[ts] or zv[ts] >= q90[ts]:
            v = vz[ts]
            if len(past) >= 15 and v >= np.quantile(past, 2 / 3):
                ref[ts] = int(-np.sign(zv[ts]))
            past.append(v)
    e = MDEHV1Engine()
    got = {}
    for ts in close.index:
        s = e.on_daily_bar(ts, close[ts], vol[ts])
        if s is not None:
            got[ts] = s.direction
    assert got == ref, (len(got), len(ref))
    assert len(ref) > 80
