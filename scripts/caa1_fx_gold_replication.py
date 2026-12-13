"""v23.168 per reports/PREREG_CAA1_FX_GOLD_REPLICATION_V23_168.md: CAA1 mechanism on 7 FX majors + XAU/USD, 2015-2023."""
import importlib.util, sys
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
sys.path.insert(0, '.')
import engine.live_signals as LS
from engine.xauusd_corpus import load_range as xau_range
spec = importlib.util.spec_from_file_location('fxcorpus', '../FX-Majors-trading/engine/corpus.py')
fxc = importlib.util.module_from_spec(spec); sys.path.insert(0, '../FX-Majors-trading'); spec.loader.exec_module(fxc)
NY = 'America/New_York'
INSTR = ['EURUSD', 'GBPUSD', 'USDJPY', 'AUDUSD', 'NZDUSD', 'USDCAD', 'USDCHF', 'XAUUSD']


def load(sym):
    if sym == 'XAUUSD':
        X = xau_range('2014-11-01', '2023-12-31').set_index('timestamp'); extra = 0.10
    else:
        X = fxc.load_range(sym, '2015-01-01', '2023-12-31'); extra = 0.2 * (0.01 if 'JPY' in sym else 0.0001)
    X = X[~X.index.duplicated()].sort_index()
    ny = X.index.tz_convert(NY)
    X['trade_date'] = (ny + pd.Timedelta(hours=7)).date                      # 17:00 NY -> next trading date
    X['hm'] = ny.hour * 60 + ny.minute
    return X, extra


def run(sym, shifts=(0.0, -0.5, -0.25, 0.25, 0.5)):
    X, extra = load(sym)
    hi = X.groupby('trade_date').high.max(); lo = X.groupby('trade_date').low.min(); ds = sorted(hi.index)
    PH = {ds[i]: hi[ds[i - 1]] for i in range(1, len(ds))}; PL = {ds[i]: lo[ds[i - 1]] for i in range(1, len(ds))}
    X['vol_ratio'] = X.volume / X.volume.rolling(20 * 1380, min_periods=1380).mean().shift(1)
    vth = X.vol_ratio.rolling(40 * 1380, min_periods=40 * 1380).quantile(2 / 3).shift(1)
    c, sp, td, hm = X.close.to_numpy(), X.spread.to_numpy(), X.trade_date.to_numpy(), X.hm.to_numpy(); idx = X.index
    out = {}
    for s in shifts:
        r = X[['high', 'low', 'close', 'trade_date', 'vol_ratio']].copy(); rg = {d: PH[d] - PL[d] for d in PH}
        r['prior_day_high'] = r.trade_date.map(lambda d: PH.get(d, np.nan) + s * rg.get(d, np.nan))
        r['prior_day_low'] = r.trade_date.map(lambda d: PL.get(d, np.nan) + s * rg.get(d, np.nan))
        ev = LS.find_absorption_tests_causal(r, vth); pos = np.flatnonzero(ev.test_dir.to_numpy() != 0); dirs = ev.test_dir.to_numpy()
        rows = []
        for i in pos:
            j = i + 15
            if j >= len(c) or td[j] != td[i] or (idx[j] - idx[i]) != pd.Timedelta(minutes=15): continue
            if 1005 <= hm[i] <= 1035 or 1005 <= hm[j] <= 1035: continue           # 16:45-17:15 NY rollover window
            d = dirs[i]; mid = c[i] + sp[i] / 2
            net = ((c[j] - (c[i] + sp[i])) if d > 0 else (c[i] - (c[j] + sp[j]))) - extra
            rows.append((idx[i], td[i], d, d * (c[j] - c[i]) / mid * 1e4, net / mid * 1e4))
        D = pd.DataFrame(rows, columns=['ts', 'day', 'dir', 'gross', 'net']); D = D[D.ts >= '2015-01-01']; D['sym'] = sym
        out[s] = D
    return out


R = {s: [] for s in (0.0, -0.5, -0.25, 0.25, 0.5)}
for sym in INSTR:
    o = run(sym)
    for s, D in o.items(): R[s].append(D)
    D = o[0.0]; print(f"{sym}: events {len(D)}, gross {D.gross.mean():+.2f} bp, net {D.net.mean():+.2f} bp", flush=True)
R = {s: pd.concat(v) for s, v in R.items()}
for s in R: R[s]['sub'] = pd.cut(R[s].ts.dt.year, bins=[2014, 2017, 2019, 2021, 2023], labels=['15-17', '18-19', '20-21', '22-23'])
A = R[0.0]; Dd = A.groupby('day').net.mean()
t_ = stats.ttest_1samp(Dd, 0); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
sub = A.groupby('sub', observed=True).net.mean()
print(f"\nPOOLED REAL: events {len(A)} on {len(Dd)} days | gross {A.gross.mean():+.2f} bp | net {A.net.mean():+.2f} bp (day-level {Dd.mean():+.2f}, one-sided p {p1:.4f})")
print('  net by sub-period:', sub.round(2).to_dict(), '| gross by sub-period:', A.groupby('sub', observed=True).gross.mean().round(2).to_dict())
B1 = Dd.mean() > 0 and p1 < .05 and (sub > 0).all()
era = lambda D, a: D[D.ts.dt.year <= 2019].gross.mean() if a == 'A' else D[D.ts.dt.year >= 2020].gross.mean()
print('  placebo gross (pooled / 2015-19 / 2020-23):', {s: (round(R[s].gross.mean(), 2), round(era(R[s], 'A'), 2), round(era(R[s], 'B'), 2)) for s in R})
B2 = A.gross.mean() > 0 and all(A.gross.mean() > R[s].gross.mean() and era(A, 'A') > era(R[s], 'A') and era(A, 'B') > era(R[s], 'B') for s in R if s != 0.0)
print(f"B1 economic PASS {bool(B1)} | B2 mechanism PASS {bool(B2)}")
ps = []
for sym, g in A.groupby('sym'):
    dd = g.groupby('day').net.mean(); tt = stats.ttest_1samp(dd, 0); ps.append((sym, g.gross.mean(), g.net.mean(), len(g), tt.pvalue / 2 if tt.statistic > 0 else 1 - tt.pvalue / 2))
hp = multipletests([x[4] for x in ps], method='holm')[1]
print('per instrument (gross, net, n, Holm p):', {x[0]: (round(x[1], 2), round(x[2], 2), x[3], round(h, 3)) for x, h in zip(ps, hp)})
print('gross by year:', A.groupby(A.ts.dt.year).gross.mean().round(2).to_dict(), '| by side:', A.groupby('dir').gross.mean().round(2).to_dict())
A.to_csv('reports/caa1_fx_gold_events_v23_168.csv', index=False)
