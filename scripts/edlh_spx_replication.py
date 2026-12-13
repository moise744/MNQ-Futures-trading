import glob, pickle
import numpy as np, pandas as pd
NY = 'America/New_York'
X = []
for f in sorted(glob.glob('data/dukascopy_index/USA500IDXUSD/*.pkl')):
    if '2019-01-01' <= f[-14:-4] < '2026-01-01': X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
X = X[~X.index.duplicated()]; R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]
rows = []
for d, g in R.groupby(R.index.date):
    if len(g) < 380: continue
    t = lambda hm: g.c.get(pd.Timestamp(f'{d} {hm}', tz=NY))
    r = dict(day=pd.Timestamp(d))
    for T, T2 in (('14:30', '15:00'), ('15:00', '15:30')):
        a, b = t(T), t(T2); r[f'm{T}'] = (a / g.o.iloc[0] - 1) * 1e4 if a else np.nan; r[f'f{T}'] = (b / a - 1) * 1e4 if a and b else np.nan
    rows.append(r)
S = pd.DataFrame(rows).sort_values('day').reset_index(drop=True)
for T in ('14:30', '15:00'):
    sc = S[f'm{T}'].abs() / S[f'm{T}'].abs().rolling(20).mean().shift(1); ev = sc > sc.shift(1).rolling(250, min_periods=120).quantile(.9)
    S[f'c{T}'] = np.where(ev, np.sign(S[f'm{T}']) * S[f'f{T}'], np.nan)
S = S[S.day.dt.year >= 2020]; S['half'] = np.where(S.day.dt.year <= 2022, 'H1', 'H2')
print(S.groupby('half')[['c14:30', 'c15:00']].agg(['mean', 'count']).round(2))
