"""v23.144 per reports/PREREG_ODM1T_MONTH_TURN_V23_144.md."""
import sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    days = pd.DatetimeIndex(sorted(S)); ym = days.to_period('M'); turn = set()
    for m in ym.unique():
        dm = days[ym == m]; turn |= set(dm[:2]) | set(dm[-2:])
    T, _ = entries(S, era)
    for t in T: rows.append(dict(day=t['day'], era=era, grp='TURN' if t['day'] in turn else 'OTHER', net=net_bp(t, sim(t))))
D = pd.DataFrame(rows); D['sub'] = pd.cut(D.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
g = D.groupby(['era', 'grp']).net.agg(['size', 'mean', lambda v: (v > 0).mean()]); g.columns = ['n', 'mean_bp', 'win']; print(g.round(3).to_string())
diff = (D[D.grp == 'TURN'].groupby('sub', observed=True).net.mean() - D[D.grp == 'OTHER'].groupby('sub', observed=True).net.mean()).round(2)
t_ = stats.ttest_ind(D[D.grp == 'TURN'].net, D[D.grp == 'OTHER'].net, equal_var=False)
print('TURN - OTHER by sub-period:', diff.to_dict(), f'| two-sided p {t_.pvalue:.4f} -> PASS {bool(((diff > 0).all() or (diff < 0).all()) and t_.pvalue < .05)}')
