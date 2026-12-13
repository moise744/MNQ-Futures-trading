"""Boundary check for v22.509: random entry time and random direction, SAME bracket (1 ATR stop, half at +0.5 ATR then
break-even, rest at +1 ATR), same windows and costs. If random entries show the same ~65% win rate, the win rate is a
property of the exit bracket, not of the setups."""
import sys; sys.path.insert(0, '.')
import numpy as np, pandas as pd
from datetime import time, date
from scipy import stats
from scripts.wsgta_method_backtest import load, indicators, simulate
rng = np.random.default_rng(7); data = load(); out = []
for key in ['old', 'new']:
    m1 = data[key]; bi = indicators(m1).set_index('end')
    rth = m1[(m1.index.time >= time(9, 30)) & (m1.index.time <= time(15, 59))]
    for dd, g in rth.groupby(rth.index.date):
        if len(g) < 380 or (key == 'new' and dd < date(2026, 1, 6)): continue
        pos = bi.index.searchsorted(g.index, side='right') - 1; A = bi.atr.to_numpy()[np.maximum(pos, 0)]
        M = dict(o=g.open.to_numpy(), h=g.high.to_numpy(), l=g.low.to_numpy(), c=g.close.to_numpy(), t=g.index.time)
        ok = [i for i, t in enumerate(M['t']) if time(9, 35) <= t <= time(15, 30) and not (time(11, 45) <= t < time(13, 0))]
        for i in rng.choice(ok, 4, replace=False):
            d = int(rng.choice([-1, 1])); a = A[i]
            if not np.isfinite(a) or a <= 0: continue
            net, _ = simulate(M, i + 1, d, M['c'][i], M['c'][i] - d * a, a)
            out.append(dict(day=dd, net=net))
T = pd.DataFrame(out); T['blk'] = T.day.map(lambda d: 'DEV' if d.year <= 2022 else ('VAL' if d.year <= 2025 else 'F26'))
for b, x in T.groupby('blk'): print(b, len(x), 'net', round(x.net.mean(), 3), 'gross', round(x.net.mean() + 1.5, 3), 'win', round((x.net > 0).mean(), 3))
