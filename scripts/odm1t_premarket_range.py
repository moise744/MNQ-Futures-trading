"""v23.145 per reports/PREREG_ODM1T_PREMARKET_RANGE_V23_145.md."""
import glob, pickle, sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
NY = 'America/New_York'


def pm_range(X, h, l, c):
    P = X.between_time('04:00', '09:29'); out = {}
    for d, g in P.groupby(P.index.date):
        if g[c].nunique() < 60: continue
        out[pd.Timestamp(d)] = (g[h].max() - g[l].min())
    return out


XA = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if '2012-01-01' <= f[-14:-4] < '2020-01-01': XA += pickle.load(open(f, 'rb'))
XA = pd.DataFrame(XA, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); XA.index = pd.to_datetime(XA.index, utc=True).tz_convert(NY)
pmA = pm_range(XA[~XA.index.duplicated()], 'h', 'l', 'c')
XB = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))['old']; XB = XB[~XB.index.duplicated()].sort_index()
pmB = pm_range(XB, 'high', 'low', 'close')
A, B = load(); rows = []
for era, S, pm in (('A', A, pmA), ('B', B, pmB)):
    T, days = entries(S, era); pos = {d: i for i, d in enumerate(days)}; rr = []
    for t in T:
        i = pos[t['day']]; r = pm.get(t['day'])
        if i == 0 or r is None: continue
        pc = S[days[i - 1]][3][389]; ratio = (r / pc * 1e4) / t['adr']
        rr.append(dict(day=t['day'], era=era, ratio=ratio, net=net_bp(t, sim(t))))
    E = pd.DataFrame(rr); E['med'] = E.ratio.shift(1).rolling(250, min_periods=60).median(); E = E.dropna(subset=['med'])
    E['grp'] = np.where(E.ratio < E.med, 'QUIET', 'BUSY'); rows.append(E)
    print(f'era {era}: ODM1-T trades {len(T)}, with a valid pre-market window and warm-up {len(E)}')
D = pd.concat(rows); D['sub'] = pd.cut(D.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
g = D.groupby(['era', 'grp']).net.agg(['size', 'mean', lambda v: (v > 0).mean()]); g.columns = ['n', 'mean_bp', 'win']; print(g.round(3).to_string())
diff = (D[D.grp == 'QUIET'].groupby('sub', observed=True).net.mean() - D[D.grp == 'BUSY'].groupby('sub', observed=True).net.mean()).round(2)
t_ = stats.ttest_ind(D[D.grp == 'QUIET'].net, D[D.grp == 'BUSY'].net, equal_var=False); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
print('QUIET - BUSY by sub-period:', diff.to_dict(), f'| one-sided p {p1:.4f} -> PASS {bool((diff > 0).all() and p1 < .05)}')
