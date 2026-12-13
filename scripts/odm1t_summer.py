"""v23.158 per reports/PREREG_ODM1T_SUMMER_V23_158.md."""
import sys
import pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    for t in entries(S, era)[0]:
        rows.append(dict(day=t['day'], era=era, m=t['day'].month, net=net_bp(t, sim(t))))
D = pd.DataFrame(rows); D['grp'] = D.m.isin([6, 7, 8]).map({True: 'SUMMER', False: 'REST'})
D['sub'] = pd.cut(D.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
print(D.pivot_table(index='era', columns='m', values='net', aggfunc='mean').round(1).to_string())
g = D.groupby(['era', 'grp']).net.agg(['size', 'mean']); print(g.round(2).to_string())
diff = (D[D.grp == 'REST'].groupby('sub', observed=True).net.mean() - D[D.grp == 'SUMMER'].groupby('sub', observed=True).net.mean()).round(2)
t_ = stats.ttest_ind(D[D.grp == 'REST'].net, D[D.grp == 'SUMMER'].net, equal_var=False); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
print('REST - SUMMER by sub-period:', diff.to_dict(), f'| one-sided p {p1:.4f} -> PASS {bool((diff > 0).all() and p1 < .05)}')
