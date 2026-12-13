"""v23.153 per reports/PREREG_ODM1T_OPEN_CLOSE_LOCATION_V23_153.md."""
import sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    T, _ = entries(S, era)
    for t in T:
        o, h, l, c = t['a']; hi, lo = h[:5].max(), l[:5].min()
        if hi <= lo: continue
        cl = (c[4] - lo) / (hi - lo); cl = cl if t['dir'] > 0 else 1 - cl
        rows.append(dict(day=t['day'], era=era, cl=cl, grp='STRONG' if cl >= 0.75 else 'FADED', net=net_bp(t, sim(t))))
D = pd.DataFrame(rows); D['sub'] = pd.cut(D.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
print('median CL', round(D.cl.median(), 3))
g = D.groupby(['era', 'grp']).net.agg(['size', 'mean', lambda v: (v > 0).mean()]); g.columns = ['n', 'mean_bp', 'win']; print(g.round(3).to_string())
diff = (D[D.grp == 'STRONG'].groupby('sub', observed=True).net.mean() - D[D.grp == 'FADED'].groupby('sub', observed=True).net.mean()).round(2)
t_ = stats.ttest_ind(D[D.grp == 'STRONG'].net, D[D.grp == 'FADED'].net, equal_var=False); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
print('STRONG - FADED by sub-period:', diff.to_dict(), f'| one-sided p {p1:.4f} -> PASS {bool((diff > 0).all() and p1 < .05)}')
