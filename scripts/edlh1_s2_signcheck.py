import pickle
import numpy as np, pandas as pd
NY = 'America/New_York'
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); keys = sorted(k for k in D if k.year >= 2024)
rows = []
for k in keys:
    g = D[k]
    if len(g) < 380: continue
    a, z = g.close.get(pd.Timestamp(f'{k} 15:00', tz=NY)), g.close.get(pd.Timestamp(f'{k} 15:59', tz=NY))
    if a is None or z is None: continue
    rows.append(dict(day=pd.Timestamp(k), m=(a / g.open.iloc[0] - 1) * 1e4, a=a, z=z))
S = pd.DataFrame(rows); sc = S.m.abs() / S.m.abs().rolling(20).mean().shift(1); S['ev'] = sc > sc.shift(1).rolling(250, min_periods=120).quantile(.9)
E = S[S.ev & (S.day >= '2026-01-01')].copy(); E['net'] = np.sign(E.m) * (E.z - E.a) - 1.5
print(E[['day', 'm', 'net']].round(1).to_string(index=False)); print(f'S2 events {len(E)}: mean net {E.net.mean():+.1f} pt, winners {(E.net > 0).sum()}/{len(E)}, total ${E.net.sum() * 2:+.0f}')
