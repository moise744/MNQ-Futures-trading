import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
NY = 'America/New_York'
G = pd.read_csv('data/external_macro/squeezemetrics_dix_gex.csv', parse_dates=['date']).set_index('date').gex
lo = G.shift(1).rolling(250, min_periods=120).quantile(1 / 3); hi = G.shift(1).rolling(250, min_periods=120).quantile(2 / 3)
st = pd.Series(np.where(G < lo, 'LOW', np.where(G > hi, 'HIGH', 'MID')), index=G.index)[lo.notna()]
def sess(R, o, c):
    out = []
    for d, g in R.groupby(R.index.date):
        if len(g) < 380: continue
        a = g[c].get(pd.Timestamp(f'{d} 11:59', tz=NY)); z = g[c].get(pd.Timestamp(f'{d} 15:59', tz=NY))
        if a is None or z is None: continue
        prev = st[st.index < pd.Timestamp(d)]
        if not len(prev): continue
        out.append(dict(day=pd.Timestamp(d), s=prev.iloc[-1], m=a - g[o].iloc[0], aft=(z - a) / a * 1e4, a=a))
    return pd.DataFrame(out)
X = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
X = X[~X.index.duplicated()]; R = X.between_time('09:30', '15:59')
A = sess(R[R.index.dayofweek < 5], 'o', 'c'); A['cost'] = 0.942
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
B = sess(pd.concat([g for k, g in D.items() if 2020 <= k.year <= 2025]).sort_index(), 'open', 'close'); B['cost'] = 1.5 / B.a * 1e4
S = pd.concat([A, B]).reset_index(drop=True); S['net'] = np.sign(S.m) * S.aft - S.cost
S['sub'] = pd.cut(S.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
for s in ('LOW', 'MID', 'HIGH'):
    g = S[S.s == s]; print(f'{s}: n {len(g)} net {g.net.mean():+.2f} bp (p {stats.ttest_1samp(g.net, 0).pvalue:.3f}) | sub:', {k: round(x.net.mean(), 2) for k, x in g.groupby("sub", observed=True)})
L, H = S[S.s == 'LOW'], S[S.s == 'HIGH']
diff = {k: round(L[L['sub'] == k].net.mean() - H[H['sub'] == k].net.mean(), 2) for k in ['12-15', '16-19', '20-22', '23-25']}
ok = all(L[L['sub'] == k].net.mean() > 0 for k in diff) and all(v > 0 for v in diff.values()) and stats.ttest_1samp(L.net, 0).pvalue < .05
print('LOW-HIGH by sub-period:', diff, '| PASS', ok)
