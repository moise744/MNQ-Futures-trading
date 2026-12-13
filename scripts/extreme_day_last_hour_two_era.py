import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
NY = 'America/New_York'
def sess(R, o, c, cost):
    out = []
    for d, g in R.groupby(R.index.date):
        if len(g) < 380: continue
        a = g[c].get(pd.Timestamp(f'{d} 15:00', tz=NY)); z = g[c].get(pd.Timestamp(f'{d} 15:59', tz=NY))
        if a is None or z is None: continue
        out.append(dict(day=pd.Timestamp(d), m=(a / g[o].iloc[0] - 1) * 1e4, lh=(z / a - 1) * 1e4, cost=cost if cost else 1.5 / a * 1e4))
    S = pd.DataFrame(out).sort_values('day').reset_index(drop=True)
    sc = S.m.abs() / S.m.abs().rolling(20).mean().shift(1); S['ev'] = sc > sc.shift(1).rolling(250, min_periods=120).quantile(.9); return S
X = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
X = X[~X.index.duplicated()]; R = X.between_time('09:30', '15:59')
A = sess(R[R.index.dayofweek < 5], 'o', 'c', 0.942)
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
B = sess(pd.concat([g for k, g in D.items() if 2020 <= k.year <= 2025]).sort_index(), 'open', 'close', None)
S = pd.concat([A, B]).reset_index(drop=True); E = S[S.ev].copy()
E['fade'] = -np.sign(E.m) * E.lh - E.cost; E['cont'] = np.sign(E.m) * E.lh - E.cost
E['sub'] = pd.cut(E.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
for col in ('fade', 'cont'):
    sub = {k: (round(g[col].mean(), 2), len(g)) for k, g in E.groupby('sub', observed=True)}; p = stats.ttest_1samp(E[col], 0).pvalue
    print(f'{col}: n {len(E)} net {E[col].mean():+.2f} bp p {p:.3f} | sub {sub} | PASS {all(v[0] > 0 for v in sub.values()) and p < .05}')
