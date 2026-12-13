import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
NY = 'America/New_York'
def third_friday(ts):
    d = pd.Timestamp(ts.year, ts.month, 1); fr = [x for x in pd.date_range(d, periods=31) if x.month == ts.month and x.weekday() == 4]; return fr[2]
def sess(R, o, c):
    out = []
    for d, g in R.groupby(R.index.date):
        if len(g) < 380: continue
        out.append(dict(day=pd.Timestamp(d), r=(g[c].iloc[-1] / g[o].iloc[0] - 1) * 1e4))
    return pd.DataFrame(out)
X = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
X = X[~X.index.duplicated()]; R = X.between_time('09:30', '15:59'); A = sess(R[R.index.dayofweek < 5], 'o', 'c'); A['cost'] = 0.942
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
B = sess(pd.concat([g for k, g in D.items() if 2020 <= k.year <= 2025]).sort_index(), 'open', 'close'); B['cost'] = 0.942
S = pd.concat([A, B]).reset_index(drop=True)
def wk(d):
    tf = third_friday(d); mon = tf - pd.Timedelta(days=4)
    if mon <= d <= tf: return 'OPEX'
    if mon + pd.Timedelta(days=7) <= d <= tf + pd.Timedelta(days=7): return 'AFTER'
    return 'OTHER'
S['w'] = S.day.map(wk); S['sub'] = pd.cut(S.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
for w in ('OPEX', 'AFTER', 'OTHER'): g = S[S.w == w]; print(w, len(g), round(g.r.mean(), 2), {k: round(x.r.mean(), 1) for k, x in g.groupby('sub', observed=True)})
O, Af = S[S.w == 'OPEX'], S[S.w == 'AFTER']
d = {k: round(O[O['sub'] == k].r.mean() - Af[Af['sub'] == k].r.mean(), 2) for k in ['12-15', '16-19', '20-22', '23-25']}
p = stats.ttest_ind(O.r, Af.r, equal_var=False).pvalue
tr = {k: round((O[O['sub'] == k].r - O[O['sub'] == k].cost).mean(), 2) for k in d}
print('OPEX minus AFTER:', d, f'p {p:.3f} | long OPEX-week net:', tr, '| PASS', all(v > 0 for v in d.values()) and all(v > 0 for v in tr.values()) and p < .05)
