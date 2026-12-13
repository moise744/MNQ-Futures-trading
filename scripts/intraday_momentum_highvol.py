"""Intraday momentum on high-volatility days (v22.512). Literature-pre-specified conditioning: Gao, Han, Li & Zhou (2018,
JFE) report intraday momentum (first half-hour -> last half-hour) is stronger on high-volatility days; v22.508 found
morning->afternoon continuation only in the volatile years. Pre-registered (before any result):
  G1 first-30 (prior RTH close -> 09:59 close) sign -> trade 15:29->15:59 | prior-day VIX (FRED VIXCLS) top tercile
  G2 same | first-30-minute range / ATR20 top tercile (known at 10:00)
  G3 morning (09:30 open -> 11:59 close) sign -> trade 11:59->15:59 | prior-day VIX top tercile
  G4 same | first-30-minute range / ATR20 top tercile
Terciles are causal (expanding over prior days, >=250 obs). Controls (low+mid terciles) reported, not tested.
Cost 1.5 pt; DEV 2020-22, VAL 2023-25, fresh 2026; >1.5% open gaps skipped (roll guard). Holm over G1-G4."""
import pickle
import numpy as np, pandas as pd
from scipy import stats
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); days = sorted(D)
vix = pd.read_csv('data/external_macro/fred_vixcls.csv', parse_dates=['observation_date']).dropna()
vix = vix[pd.to_numeric(vix.VIXCLS, errors='coerce').notna()]; vix['v'] = vix.VIXCLS.astype(float); vix = vix.set_index('observation_date').v
rows = []; ranges = []; prev = None
for d in days:
    g = D[d]
    if len(g) < 390: prev = g; ranges.append(g.high.max() - g.low.min()); continue
    o, h, l, c = g.open.to_numpy(), g.high.to_numpy(), g.low.to_numpy(), g.close.to_numpy()
    if prev is not None and len(ranges) >= 20 and abs(o[0] / prev.close.iloc[-1] - 1) <= .015:
        pc = prev.close.iloc[-1]; atr = np.mean(ranges[-20:])
        v = vix[vix.index < pd.Timestamp(d)]
        rows.append(dict(day=pd.Timestamp(d), vix=v.iloc[-1] if len(v) else np.nan, er=(h[:30].max() - l[:30].min()) / atr,
                         f30=c[29] - pc, last30=c[389] - c[359], morn=c[149] - o[0], aft=c[389] - c[149]))
    prev = g; ranges.append(g.high.max() - g.low.min())
X = pd.DataFrame(rows)
for col in ['vix', 'er']:
    q = X[col].expanding(250).quantile(2 / 3).shift(1); X[f'hi_{col}'] = X[col] > q; X.loc[q.isna(), f'hi_{col}'] = np.nan
X['G13'] = np.sign(X.f30) * X.last30; X['G34'] = np.sign(X.morn) * X.aft
X['blk'] = X.day.dt.year.map(lambda y: 'DEV' if y <= 2022 else ('VAL' if y <= 2025 else 'F26'))
tests = {'G1 first30->last30 | hi VIX': ('G13', 'hi_vix'), 'G2 first30->last30 | hi early range': ('G13', 'hi_er'),
         'G3 morning->afternoon | hi VIX': ('G34', 'hi_vix'), 'G4 morning->afternoon | hi early range': ('G34', 'hi_er')}
out = []
for name, (y, s) in tests.items():
    for cond, lab in [(True, name), (False, name.split('|')[0] + '| control (low/mid)')]:
        g = X[X[s] == cond]; r = {'test': lab}
        for b in ['DEV', 'VAL', 'F26']:
            x = g[g.blk == b][y].dropna(); r[f'{b}_n'] = len(x); r[f'{b}_mean'] = x.mean(); r[f'{b}_net'] = x.mean() - 1.5
            r[f'{b}_win'] = (x > 1.5).mean(); r[f'{b}_p'] = stats.ttest_1samp(x, 0).pvalue if len(x) > 2 else np.nan
        r['pool_p'] = stats.ttest_1samp(g[g.blk != 'F26'][y].dropna(), 0).pvalue
        r['SURVIVES'] = bool(cond and r['DEV_net'] > 0 and r['VAL_net'] > 0 and r['DEV_p'] < .05 and r['VAL_p'] < .05)
        out.append(r)
O = pd.DataFrame(out); t = ~O.test.str.contains('control'); ps = O.loc[t, 'pool_p']; run = 0; O['holm'] = np.nan
for k, i in enumerate(ps.sort_values().index): run = max(run, min(1, (len(ps) - k) * ps[i])); O.loc[i, 'holm'] = run
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30); print(O.round(3).to_string(index=False))
X.to_csv('reports/intraday_momentum_highvol_days.csv', index=False)
for name, (y, s) in tests.items():
    g = X[X[s] == True]; print(name, ' by year:', ' '.join(f'{yr}:{gg[y].mean():+.1f}(n{len(gg)})' for yr, gg in g.groupby(g.day.dt.year)))
