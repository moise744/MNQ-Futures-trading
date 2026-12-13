"""v23.148 per reports/PREREG_ODM1T_EQUITY_FILTER_V23_148.md."""
import sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
A, B = load(); parts = []
for era, S in (('A', A), ('B', B)):
    T, _ = entries(S, era)
    E = pd.DataFrame([dict(day=t['day'], era=era, net=net_bp(t, sim(t))) for t in T])
    E['prev20'] = E.net.shift(1).rolling(20, min_periods=20).mean(); E = E.dropna(subset=['prev20'])
    E['grp'] = np.where(E.prev20 > 0, 'HOT', 'COLD'); parts.append(E)
D = pd.concat(parts); D['sub'] = pd.cut(D.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
g = D.groupby(['era', 'grp']).net.agg(['size', 'mean', lambda v: (v > 0).mean()]); g.columns = ['n', 'mean_bp', 'win']; print(g.round(3).to_string())
diff = (D[D.grp == 'HOT'].groupby('sub', observed=True).net.mean() - D[D.grp == 'COLD'].groupby('sub', observed=True).net.mean()).round(2)
t_ = stats.ttest_ind(D[D.grp == 'HOT'].net, D[D.grp == 'COLD'].net, equal_var=False); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
print('HOT share', round((D.grp == 'HOT').mean(), 2), '| HOT - COLD by sub-period:', diff.to_dict(), f'| one-sided p {p1:.4f} -> PASS {bool((diff > 0).all() and p1 < .05)}')
for era in ('A', 'B'):
    x = D[D.era == era]; print(f'era {era}: always {x.net.mean():+.2f} bp (Sharpe {x.net.mean() / x.net.std():.3f}) | only HOT {x[x.grp == "HOT"].net.mean():+.2f} (Sharpe {x[x.grp == "HOT"].net.mean() / x[x.grp == "HOT"].net.std():.3f})')
