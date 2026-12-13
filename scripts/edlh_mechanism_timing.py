import glob, pickle
import numpy as np, pandas as pd
NY = 'America/New_York'
def sess(R, o, c):
    out = []
    for d, g in R.groupby(R.index.date):
        if len(g) < 380: continue
        t = lambda hm: g[c].get(pd.Timestamp(f'{d} {hm}', tz=NY))
        a, b, z = t('15:00'), t('15:30'), t('15:59')
        if None in (a, b, z): continue
        out.append(dict(day=pd.Timestamp(d), m=(a / g[o].iloc[0] - 1) * 1e4, h1=(b / a - 1) * 1e4, h2=(z / b - 1) * 1e4))
    S = pd.DataFrame(out).sort_values('day').reset_index(drop=True)
    sc = S.m.abs() / S.m.abs().rolling(20).mean().shift(1); S['ev'] = sc > sc.shift(1).rolling(250, min_periods=120).quantile(.9); return S
X = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
X = X[~X.index.duplicated()]; R = X.between_time('09:30', '15:59'); A = sess(R[R.index.dayofweek < 5], 'o', 'c')
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); B = sess(pd.concat([g for k, g in D.items() if 2019 <= k.year <= 2025]).sort_index(), 'open', 'close'); B = B[B.day.dt.year >= 2020]
E = pd.concat([A[A.ev], B[B.ev]]); s = np.sign(E.m); E['H1'] = s * E.h1; E['H2'] = s * E.h2
E['sub'] = pd.cut(E.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
print(E.groupby('sub', observed=True)[['H1', 'H2']].mean().round(2)); print('all', E[['H1', 'H2']].mean().round(2).to_dict())
print('DOWN days:', E[s < 0][['H1', 'H2']].mean().round(2).to_dict(), '| UP days:', E[s > 0][['H1', 'H2']].mean().round(2).to_dict())
