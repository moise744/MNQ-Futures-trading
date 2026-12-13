import glob, pickle
import numpy as np, pandas as pd
NY = 'America/New_York'
X = []
for f in sorted(glob.glob('data/dukascopy_index/USTBONDTRUSD/*.pkl')):
    if '2020-01-01' <= f[-14:-4] < '2026-01-01': X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY); bond = X[~X.index.duplicated()].c
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); keys = sorted(k for k in D if 2019 <= k.year <= 2025)
rows = []
for k in keys:
    g = D[k]
    if len(g) < 380: continue
    a, b = g.close.get(pd.Timestamp(f'{k} 15:00', tz=NY)), g.close.get(pd.Timestamp(f'{k} 15:30', tz=NY))
    if a is None or b is None: continue
    b0, b1 = bond.asof(pd.Timestamp(f'{k} 09:30', tz=NY)), bond.asof(pd.Timestamp(f'{k} 15:00', tz=NY))
    rows.append(dict(day=pd.Timestamp(k), m=(a / g.open.iloc[0] - 1) * 1e4, f=b - a, bm=(b1 / b0 - 1) * 1e4 if pd.notna(b0) and pd.notna(b1) else np.nan))
S = pd.DataFrame(rows); sc = S.m.abs() / S.m.abs().rolling(20).mean().shift(1); S['ev'] = sc > sc.shift(1).rolling(250, min_periods=120).quantile(.9)
E = S[S.ev & (S.day.dt.year >= 2020)].dropna(subset=['bm']).copy(); E['cont'] = np.sign(E.m) * E.f
E['kind'] = np.where(np.sign(E.m) != np.sign(E.bm), 'MIRROR', 'SAME'); E['half'] = np.where(E.day.dt.year <= 2022, 'H1', 'H2')
print(E.groupby(['kind', 'half']).cont.agg(['mean', 'count']).round(1)); print(E.groupby('kind').cont.agg(['mean', 'median', 'count']).round(1))
