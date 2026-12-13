"""v23.159 per reports/PREREG_ODM1T_PREMARKET_VOLUME_V23_159.md."""
import glob, pickle, sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
NY = 'America/New_York'


def pm_vol(X, c, v):
    P = X.between_time('04:00', '09:29'); out = {}
    for d, g in P.groupby(P.index.date):
        if g[c].nunique() < 60: continue
        out[pd.Timestamp(d)] = g[v].sum()
    s = pd.Series(out).sort_index(); return (s / s.shift(1).rolling(20, min_periods=10).mean()).dropna()


XA = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if '2012-01-01' <= f[-14:-4] < '2020-01-01': XA += pickle.load(open(f, 'rb'))
XA = pd.DataFrame(XA, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); XA.index = pd.to_datetime(XA.index, utc=True).tz_convert(NY)
vA = pm_vol(XA[~XA.index.duplicated()], 'c', 'v')
XB = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))['old']; XB = XB[~XB.index.duplicated()].sort_index()
vB = pm_vol(XB, 'close', 'volume')
A, B = load(); parts = []
for era, S, vv in (('A', A, vA), ('B', B, vB)):
    rr = [dict(day=t['day'], era=era, V=vv[t['day']], net=net_bp(t, sim(t))) for t in entries(S, era)[0] if t['day'] in vv.index]
    E = pd.DataFrame(rr); E['med'] = E.V.shift(1).rolling(250, min_periods=60).median(); E = E.dropna(subset=['med'])
    E['grp'] = np.where(E.V >= E.med, 'HEAVY', 'LIGHT'); parts.append(E)
D = pd.concat(parts); D['sub'] = pd.cut(D.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
g = D.groupby(['era', 'grp']).net.agg(['size', 'mean', lambda x: (x > 0).mean()]); g.columns = ['n', 'mean_bp', 'win']; print(g.round(3).to_string())
diff = (D[D.grp == 'HEAVY'].groupby('sub', observed=True).net.mean() - D[D.grp == 'LIGHT'].groupby('sub', observed=True).net.mean()).round(2)
t_ = stats.ttest_ind(D[D.grp == 'HEAVY'].net, D[D.grp == 'LIGHT'].net, equal_var=False)
print('HEAVY - LIGHT by sub-period:', diff.to_dict(), f'| two-sided p {t_.pvalue:.4f} -> PASS {bool(((diff > 0).all() or (diff < 0).all()) and t_.pvalue < .05)}')
