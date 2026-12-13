"""v23.156 per reports/PREREG_ODM1T_WEEKDAY_V23_156.md."""
import sys
import pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    for t in entries(S, era)[0]:
        rows.append(dict(day=t['day'], era=era, wd=t['day'].dayofweek, net=net_bp(t, sim(t))))
D = pd.DataFrame(rows); D['grp'] = D.wd.map(lambda w: 'MON' if w == 0 else 'TUE-FRI')
D['sub'] = pd.cut(D.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
print(D.pivot_table(index='era', columns='wd', values='net', aggfunc=['mean', 'size']).round(2).to_string())
diff = (D[D.grp == 'MON'].groupby('sub', observed=True).net.mean() - D[D.grp != 'MON'].groupby('sub', observed=True).net.mean()).round(2)
t_ = stats.ttest_ind(D[D.grp == 'MON'].net, D[D.grp != 'MON'].net, equal_var=False)
print('MON - TUE-FRI by sub-period:', diff.to_dict(), f'| two-sided p {t_.pvalue:.4f} -> PASS {bool(((diff > 0).all() or (diff < 0).all()) and t_.pvalue < .05)}')
