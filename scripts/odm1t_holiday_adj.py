"""v23.155 per reports/PREREG_ODM1T_HOLIDAY_ADJ_V23_155.md."""
import sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    T, _ = entries(S, era); alld = sorted(S); pos = {d: i for i, d in enumerate(alld)}
    def bgap(a, b): return len(pd.bdate_range(a, b)) - 1
    for t in T:
        i = pos[t['day']]
        if i == 0 or i == len(alld) - 1: continue
        adj = bgap(alld[i - 1], t['day']) > 1 or bgap(t['day'], alld[i + 1]) > 1
        rows.append(dict(day=t['day'], era=era, grp='HOLADJ' if adj else 'OTHER', net=net_bp(t, sim(t))))
D = pd.DataFrame(rows); D['sub'] = pd.cut(D.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
g = D.groupby(['era', 'grp']).net.agg(['size', 'mean', lambda v: (v > 0).mean()]); g.columns = ['n', 'mean_bp', 'win']; print(g.round(3).to_string())
diff = (D[D.grp == 'OTHER'].groupby('sub', observed=True).net.mean() - D[D.grp == 'HOLADJ'].groupby('sub', observed=True).net.mean()).round(2)
t_ = stats.ttest_ind(D[D.grp == 'OTHER'].net, D[D.grp == 'HOLADJ'].net, equal_var=False); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
print('OTHER - HOLADJ by sub-period:', diff.to_dict(), f'| one-sided p {p1:.4f} -> PASS {bool((diff > 0).all() and p1 < .05)}')
