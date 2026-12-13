import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
NY = 'America/New_York'
P = pd.read_csv('data/cboe/equitypc.csv', skiprows=2); P.columns = [c.strip() for c in P.columns]
P['DATE'] = pd.to_datetime(P.DATE.astype(str).str.strip(), format='mixed'); P = P.set_index('DATE')['P/C Ratio'].astype(float)
z = (P - P.rolling(20).mean().shift(1)) / P.rolling(20).std().shift(1)
X = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
X = X[~X.index.duplicated()]; R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]
rows = []
for d, g in R.groupby(R.index.date):
    if len(g) < 380: continue
    rows.append(dict(day=pd.Timestamp(d), o=g.o.iloc[0], c=g.c.iloc[-1]))
S = pd.DataFrame(rows).sort_values('day').reset_index(drop=True); S['pc'] = S.c.shift(1)
S['rth'] = (S.c / S.o - 1) * 1e4; S['on'] = (S.o / S.pc - 1) * 1e4
S['z'] = [z[z.index < d].iloc[-1] if len(z[z.index < d]) else np.nan for d in S.day]
S = S.dropna(subset=['z', 'on']); S = S[S.day <= '2019-10-04']; S['sub'] = np.where(S.day.dt.year <= 2015, '12-15', '16-19')
for y in ('rth', 'on'):
    r = stats.spearmanr(S.z, S[y]); print(f'z -> {y}: rho {r.correlation:+.3f} p {r.pvalue:.3f} | sub', {k: round(stats.spearmanr(g.z, g[y]).correlation, 3) for k, g in S.groupby('sub')})
net = np.sign(S.z) * S.rth - 0.942
print(f'contrarian trade (long if P/C high): net {net.mean():+.2f} bp p {stats.ttest_1samp(net, 0).pvalue:.3f} | sub', {k: round(net[g.index].mean(), 2) for k, g in S.groupby('sub')})
S['q'] = pd.qcut(S.z, 5, labels=False); print('quintile RTH bp:', S.groupby('q').rth.mean().round(2).to_dict())
