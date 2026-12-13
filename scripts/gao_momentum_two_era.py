"""Gao intraday momentum two-era, per reports/PREREG_GAO_INTRADAY_MOMENTUM_TWO_ERA_V23_62.md."""
import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
NY = 'America/New_York'
def sess(R, o, h, l, c):
    out = []
    for d, g in R.groupby(R.index.date):
        if len(g) < 380: continue
        t = lambda hm: g[c].get(pd.Timestamp(f'{d} {hm}', tz=NY))
        out.append(dict(day=pd.Timestamp(d), c10=t('10:00'), c1530=t('15:30'), c1559=t('15:59'), cl=g[c].iloc[-1], rng=(g[h].max() - g[l].min()) / g[o].iloc[0]))
    S = pd.DataFrame(out).sort_values('day').reset_index(drop=True); S['pc'] = S.cl.shift(1); return S
X = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
X = X[~X.index.duplicated()]; R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]
A = sess(R, 'o', 'h', 'l', 'c'); A['cost'] = 0.942
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
B = sess(pd.concat([g for k, g in D.items() if 2020 <= k.year <= 2025]).sort_index(), 'open', 'high', 'low', 'close'); B['cost'] = 1.5 / B.c10 * 1e4
out = []
for S in (A, B):
    S = S.dropna(subset=['pc', 'c10', 'c1530', 'c1559']).copy()
    S['R1'] = (S.c10 / S.pc - 1) * 1e4; S['R2'] = (S.c1559 / S.c1530 - 1) * 1e4
    rv = S.rng.rolling(20).mean().shift(1); S['hv'] = rv > rv.shift(1).rolling(250, min_periods=120).quantile(2 / 3)
    S['net'] = np.sign(S.R1) * S.R2 - S.cost; out.append(S)
S = pd.concat(out).reset_index(drop=True); S['sub'] = pd.cut(S.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
for lab, Z in (('ALL days', S), ('HIGH-vol days (causal)', S[S.hv])):
    r = stats.spearmanr(Z.R1, Z.R2); p = stats.ttest_1samp(Z.net, 0).pvalue
    sub = {k: (round(stats.spearmanr(g.R1, g.R2).correlation, 3), round(g.net.mean(), 2), len(g)) for k, g in Z.groupby('sub', observed=True)}
    ok = all(v[0] > 0 for v in sub.values()) and all(v[1] > 0 for v in sub.values()) and p < .05
    print(f'{lab}: rho {r.correlation:+.3f} (p {r.pvalue:.3f}) | trade net {Z.net.mean():+.2f} bp p {p:.3f} | by sub-period (rho, net bp, n): {sub} | PASS {ok}')
