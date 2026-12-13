"""v23.143 per reports/PREREG_ODM1T_PREOPEN_ALIGN_V23_143.md."""
import glob, pickle, sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
NY = 'America/New_York'


def pre_moves(X, col_o, col_c):
    P = X.between_time('08:30', '09:29'); out = {}
    for d, g in P.groupby(P.index.date):
        if g[col_c].nunique() < 20: continue
        out[pd.Timestamp(d)] = g[col_c].iloc[-1] / g[col_o].iloc[0] - 1
    return out


XA = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if '2012-01-01' <= f[-14:-4] < '2020-01-01': XA += pickle.load(open(f, 'rb'))
XA = pd.DataFrame(XA, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); XA.index = pd.to_datetime(XA.index, utc=True).tz_convert(NY)
preA = pre_moves(XA[~XA.index.duplicated()], 'o', 'c')
XB = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))['old']; preB = pre_moves(XB[~XB.index.duplicated()].sort_index(), 'open', 'close')
A, B = load(); rows = []
for era, S, pre in (('A', A, preA), ('B', B, preB)):
    T, _ = entries(S, era)
    for t in T:
        p = pre.get(t['day'])
        if p is None or p == 0: continue
        rows.append(dict(day=t['day'], era=era, grp='ALIGN' if np.sign(p) == t['dir'] else 'AGAINST', net=net_bp(t, sim(t))))
D = pd.DataFrame(rows); D['sub'] = pd.cut(D.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
g = D.groupby(['era', 'grp']).net.agg(['size', 'mean', lambda v: (v > 0).mean()]); g.columns = ['n', 'mean_bp', 'win']; print(g.round(3).to_string())
diff = (D[D.grp == 'ALIGN'].groupby('sub', observed=True).net.mean() - D[D.grp == 'AGAINST'].groupby('sub', observed=True).net.mean()).round(2)
t_ = stats.ttest_ind(D[D.grp == 'ALIGN'].net, D[D.grp == 'AGAINST'].net, equal_var=False); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
print('ALIGN - AGAINST by sub-period:', diff.to_dict(), f'| one-sided p {p1:.4f} -> PASS {bool((diff > 0).all() and p1 < .05)}')
