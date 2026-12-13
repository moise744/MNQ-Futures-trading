"""v23.150 per reports/PREREG_ODM1T_PRIOR_CLOSE_FLOW_V23_150.md."""
import sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    T, days = entries(S, era); pos = {d: i for i, d in enumerate(days)}
    for t in T:
        i = pos[t['day']]
        if i == 0: continue
        p = days[i - 1]
        if (t['day'] - p).days > 4 or (era == 'B' and p.year != t['day'].year): continue
        c = S[p][3]; e = c[389] / c[359] - 1
        if e == 0: continue
        rows.append(dict(day=t['day'], era=era, grp='SAME' if np.sign(e) == t['dir'] else 'OPPOSITE', net=net_bp(t, sim(t))))
D = pd.DataFrame(rows); D['sub'] = pd.cut(D.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
g = D.groupby(['era', 'grp']).net.agg(['size', 'mean', lambda v: (v > 0).mean()]); g.columns = ['n', 'mean_bp', 'win']; print(g.round(3).to_string())
diff = (D[D.grp == 'SAME'].groupby('sub', observed=True).net.mean() - D[D.grp == 'OPPOSITE'].groupby('sub', observed=True).net.mean()).round(2)
t_ = stats.ttest_ind(D[D.grp == 'SAME'].net, D[D.grp == 'OPPOSITE'].net, equal_var=False)
print('SAME - OPPOSITE by sub-period:', diff.to_dict(), f'| two-sided p {t_.pvalue:.4f} -> PASS {bool(((diff > 0).all() or (diff < 0).all()) and t_.pvalue < .05)}')
