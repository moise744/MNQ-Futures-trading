"""v23.140 per reports/PREREG_ODM1T_PRIOR_RANGE_V23_140.md."""
import sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp, E0
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    T, days = entries(S, era); pos = {d: i for i, d in enumerate(days)}
    for t in T:
        i = pos[t['day']]
        if i == 0: continue
        p = days[i - 1]
        if (t['day'] - p).days > 4 or (era == 'B' and p.year != t['day'].year): continue
        ph, pl = S[p][1].max(), S[p][2].min(); ep = t['a'][0][E0]
        out = (ep > ph) if t['dir'] > 0 else (ep < pl)
        rows.append(dict(day=t['day'], era=era, grp='OUTSIDE' if out else 'INSIDE', net=net_bp(t, sim(t))))
D = pd.DataFrame(rows); D['sub'] = pd.cut(D.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
g = D.groupby(['era', 'grp']).net.agg(['size', 'mean', lambda v: (v > 0).mean(), lambda v: v.mean() / v.std()]); g.columns = ['n', 'mean_bp', 'win', 'sharpe']
print(g.round(3).to_string())
diff = (D[D.grp == 'OUTSIDE'].groupby('sub', observed=True).net.mean() - D[D.grp == 'INSIDE'].groupby('sub', observed=True).net.mean()).round(2)
t_ = stats.ttest_ind(D[D.grp == 'OUTSIDE'].net, D[D.grp == 'INSIDE'].net, equal_var=False); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
print('OUTSIDE - INSIDE by sub-period:', diff.to_dict(), f'| one-sided p {p1:.4f} -> PASS {bool((diff > 0).all() and p1 < .05)}')
