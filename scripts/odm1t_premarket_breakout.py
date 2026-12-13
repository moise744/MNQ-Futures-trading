"""v23.151 per reports/PREREG_ODM1T_PREMARKET_BREAKOUT_V23_151.md."""
import glob, pickle, sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp, E0
NY = 'America/New_York'


def pm_hl(X, h, l, c, o):
    P = X.between_time('04:00', '09:29'); out = {}
    for d, g in P.groupby(P.index.date):
        if g[c].nunique() < 60: continue
        out[pd.Timestamp(d)] = (g[h].max(), g[l].min())
    op = X.between_time('09:30', '09:30')[o]; op.index = pd.to_datetime(op.index.date)
    return out, op


XA = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if '2012-01-01' <= f[-14:-4] < '2020-01-01': XA += pickle.load(open(f, 'rb'))
XA = pd.DataFrame(XA, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); XA.index = pd.to_datetime(XA.index, utc=True).tz_convert(NY)
pmA, opA = pm_hl(XA[~XA.index.duplicated()], 'h', 'l', 'c', 'o')
XB = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))['old']; XB = XB[~XB.index.duplicated()].sort_index()
pmB, opB = pm_hl(XB, 'high', 'low', 'close', 'open')
A, B = load(); rows = []
for era, S, pm, op in (('A', A, pmA, opA), ('B', B, pmB, opB)):
    T, _ = entries(S, era); chk = []
    for t in T:
        r = pm.get(t['day'])
        if r is None: continue
        o = t['a'][0]
        if t['day'] in op.index: chk.append(abs(float(np.atleast_1d(op.loc[t['day']])[0]) - o[0]))
        e = o[E0]; out = (e > r[0]) if t['dir'] > 0 else (e < r[1])
        rows.append(dict(day=t['day'], era=era, grp='OUTSIDE' if out else 'INSIDE', net=net_bp(t, sim(t))))
    print(f'era {era}: boundary |24h 09:30 open - session open| median {np.median(chk):.3f}, n {len(chk)}')
D = pd.DataFrame(rows); D['sub'] = pd.cut(D.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
g = D.groupby(['era', 'grp']).net.agg(['size', 'mean', lambda v: (v > 0).mean()]); g.columns = ['n', 'mean_bp', 'win']; print(g.round(3).to_string())
diff = (D[D.grp == 'OUTSIDE'].groupby('sub', observed=True).net.mean() - D[D.grp == 'INSIDE'].groupby('sub', observed=True).net.mean()).round(2)
t_ = stats.ttest_ind(D[D.grp == 'OUTSIDE'].net, D[D.grp == 'INSIDE'].net, equal_var=False); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
print('OUTSIDE - INSIDE by sub-period:', diff.to_dict(), f'| one-sided p {p1:.4f} -> PASS {bool((diff > 0).all() and p1 < .05)}')
