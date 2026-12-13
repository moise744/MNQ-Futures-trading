"""v23.147 per reports/PREREG_ODM1T_OPEN_EFFICIENCY_V23_147.md."""
import sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
A, B = load(); parts = []
for era, S in (('A', A), ('B', B)):
    T, _ = entries(S, era); rr = []
    for t in T:
        o, h, l, c = t['a']
        path = np.abs(np.diff(np.r_[o[0], c[:5]])).sum()                 # open -> each 1-minute close, absolute steps
        er = abs(c[4] - o[0]) / path if path > 0 else np.nan
        rr.append(dict(day=t['day'], era=era, er=er, net=net_bp(t, sim(t))))
    E = pd.DataFrame(rr).dropna(subset=['er']); E['med'] = E.er.shift(1).rolling(250, min_periods=60).median(); E = E.dropna(subset=['med'])
    E['grp'] = np.where(E.er >= E.med, 'CLEAN', 'CHOPPY'); parts.append(E)
D = pd.concat(parts); D['sub'] = pd.cut(D.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
print('ER median', round(D.er.median(), 3))
g = D.groupby(['era', 'grp']).net.agg(['size', 'mean', lambda v: (v > 0).mean()]); g.columns = ['n', 'mean_bp', 'win']; print(g.round(3).to_string())
diff = (D[D.grp == 'CLEAN'].groupby('sub', observed=True).net.mean() - D[D.grp == 'CHOPPY'].groupby('sub', observed=True).net.mean()).round(2)
t_ = stats.ttest_ind(D[D.grp == 'CLEAN'].net, D[D.grp == 'CHOPPY'].net, equal_var=False); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
print('CLEAN - CHOPPY by sub-period:', diff.to_dict(), f'| one-sided p {p1:.4f} -> PASS {bool((diff > 0).all() and p1 < .05)}')
