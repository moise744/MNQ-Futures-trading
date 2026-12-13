import glob, pickle
import numpy as np, pandas as pd
NY = 'America/New_York'; WIN = ['13:30', '14:00', '14:30', '15:00']
def plus30(hm): h, m = map(int, hm.split(':')); m += 30; return f'{h + m // 60:02d}:{m % 60:02d}'
def sess(R, o, c):
    out = []
    for d, g in R.groupby(R.index.date):
        if len(g) < 380: continue
        row = dict(day=pd.Timestamp(d))
        for T in WIN:
            a, b = g[c].get(pd.Timestamp(f'{d} {T}', tz=NY)), g[c].get(pd.Timestamp(f'{d} {plus30(T)}', tz=NY))
            row[f'm{T}'] = (a / g[o].iloc[0] - 1) * 1e4 if a else np.nan; row[f'f{T}'] = (b / a - 1) * 1e4 if a and b else np.nan
        out.append(row)
    S = pd.DataFrame(out).sort_values('day').reset_index(drop=True)
    for T in WIN:
        sc = S[f'm{T}'].abs() / S[f'm{T}'].abs().rolling(20).mean().shift(1)
        ev = sc > sc.shift(1).rolling(250, min_periods=120).quantile(.9); S[f'c{T}'] = np.where(ev, np.sign(S[f'm{T}']) * S[f'f{T}'], np.nan)
    return S
X = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
X = X[~X.index.duplicated()]; R = X.between_time('09:30', '15:59'); A = sess(R[R.index.dayofweek < 5], 'o', 'c')
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); B = sess(pd.concat([g for k, g in D.items() if 2019 <= k.year <= 2025]).sort_index(), 'open', 'close'); B = B[B.day.dt.year >= 2020]
S = pd.concat([A, B]); S['sub'] = pd.cut(S.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
print(S.groupby('sub', observed=True)[[f'c{T}' for T in WIN]].mean().round(2)); print('all:', S[[f'c{T}' for T in WIN]].mean().round(2).to_dict())
