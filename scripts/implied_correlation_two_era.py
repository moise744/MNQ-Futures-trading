"""v23.80 per reports/PREREG_IMPLIED_CORRELATION_TWO_ERA_V23_80.md"""
import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
NY = 'America/New_York'
def sess(R, o, c, cost):
    out = []
    for d, g in R.groupby(R.index.date):
        if len(g) < 380: continue
        a = g[c].get(pd.Timestamp(f'{d} 11:59', tz=NY)); z = g[c].get(pd.Timestamp(f'{d} 15:59', tz=NY))
        if a is None or z is None: continue
        op = g[o].iloc[0]
        out.append(dict(day=pd.Timestamp(d), op=op, cl=z, rth=(z / op - 1) * 1e4, mor=(a / op - 1) * 1e4, aft=(z / a - 1) * 1e4, cost=cost if cost else 1.5 / op * 1e4))
    S = pd.DataFrame(out).sort_values('day').reset_index(drop=True)
    S['on'] = (S.op / S.cl.shift(1) - 1) * 1e4; return S
X = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
X = X[~X.index.duplicated()]; R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]
A = sess(R, 'o', 'c', 0.942)
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
B = sess(pd.concat([g for k, g in D.items() if 2020 <= k.year <= 2025]).sort_index(), 'open', 'close', None)
S = pd.concat([A, B]).reset_index(drop=True)
C = pd.read_csv('data/cboe_corr/COR3M.csv'); C['DATE'] = pd.to_datetime(C.DATE); C = C.set_index('DATE').CLOSE.astype(float)
Z = (C - C.shift(1).rolling(250, min_periods=200).mean()) / C.shift(1).rolling(250, min_periods=200).std()
zk = Z.copy(); zk.index = zk.index + pd.Timedelta(hours=16, minutes=15)          # first-known 16:15 ET of its date
S['z'] = [zk[zk.index < d + pd.Timedelta(hours=9, minutes=30)].iloc[-1] if (zk.index < d + pd.Timedelta(hours=9, minutes=30)).any() else np.nan for d in S.day]
# boundary: the z used for a session must come from the PRIOR calendar date or earlier
chk = S.dropna(subset=['z']).iloc[[0, 500]]; 
for _, r in chk.iterrows():
    src = zk[zk.index < r.day + pd.Timedelta(hours=9, minutes=30)].index[-1]; print('boundary', r.day.date(), '<- COR3M of', src.date(), 'OK' if src.date() < r.day.date() else 'LEAK')
S = S.dropna(subset=['z', 'on']).copy()
S['sub'] = pd.cut(S.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
S['terc'] = S.z.rank(pct=True)  # descriptive only; causal tercile below
S['hi'] = S.z > S.z.shift(1).rolling(250, min_periods=120).quantile(2 / 3); S['lo'] = S.z < S.z.shift(1).rolling(250, min_periods=120).quantile(1 / 3)
S['cont'] = np.sign(S.mor) * S.aft - S.cost
P = {}
def rep(name, x, y, pred=1):
    rho, p = stats.spearmanr(x, y); sub = {k: round(stats.spearmanr(g[0], g[1])[0], 3) for k, g in pd.DataFrame({0: x, 1: y, 's': S.loc[x.index, 'sub']}).groupby('s', observed=True)}
    P[name] = p / 2 if np.sign(rho) == pred else 1.0; print(f'{name}: n {len(x)} rho {rho:+.4f} p {p:.4f} | by sub {sub}')
rep('C1 z -> RTH', S.z, S.rth)
hi, lo = S[S.hi], S[S.lo]; t = stats.ttest_ind(hi.cont, lo.cont); P['C2'] = t.pvalue / 2 if (hi.cont.mean() > lo.cont.mean() and hi.cont.mean() > 0) else 1.0
print(f"C2 high-z cont net {hi.cont.mean():+.2f} bp (n {len(hi)}) vs low {lo.cont.mean():+.2f} (n {len(lo)}) p {t.pvalue:.3f} | high by sub {hi.groupby('sub', observed=True).cont.mean().round(2).to_dict()} | low by sub {lo.groupby('sub', observed=True).cont.mean().round(2).to_dict()}")
rep('C3 z -> overnight', S.z, S.on)
print('Holm', dict(zip(P, multipletests(list(P.values()), method='holm')[1].round(3))))
