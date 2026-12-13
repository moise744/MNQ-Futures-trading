"""v23.141 per reports/PREREG_ODM1T_VXN_CHANGE_V23_141.md."""
import sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
V = pd.read_csv('data/cboe/VXN_History.csv', parse_dates=['DATE']).set_index('DATE').CLOSE.sort_index(); vi = V.index
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    T, _ = entries(S, era)
    for t in T:
        j = vi.searchsorted(t['day']) - 1                       # last VXN close strictly before day d (= d-1)
        if j < 1: continue
        ch = V.iloc[j] - V.iloc[j - 1]
        if ch == 0: continue
        rows.append(dict(day=t['day'], era=era, grp='UP' if ch > 0 else 'DOWN', net=net_bp(t, sim(t))))
D = pd.DataFrame(rows); D['sub'] = pd.cut(D.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
g = D.groupby(['era', 'grp']).net.agg(['size', 'mean', lambda v: (v > 0).mean(), lambda v: v.mean() / v.std()]); g.columns = ['n', 'mean_bp', 'win', 'sharpe']
print(g.round(3).to_string())
diff = (D[D.grp == 'UP'].groupby('sub', observed=True).net.mean() - D[D.grp == 'DOWN'].groupby('sub', observed=True).net.mean()).round(2)
t_ = stats.ttest_ind(D[D.grp == 'UP'].net, D[D.grp == 'DOWN'].net, equal_var=False)
print('UP - DOWN by sub-period:', diff.to_dict(), f'| two-sided p {t_.pvalue:.4f} -> PASS {bool(((diff > 0).all() or (diff < 0).all()) and t_.pvalue < .05)}')
