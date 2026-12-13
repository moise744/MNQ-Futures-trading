"""v23.119 per reports/PREREG_ODM1_NASDAQ_SPECIFIC_FLOW_V23_119.md."""
import pandas as pd, numpy as np
from scipy import stats
O = pd.read_csv('reports/odm1_trades.csv', parse_dates=['day']); O = O[O.era == 'B'].set_index('day')
exec(open('scripts/nq_es_relative_open.py').read().split('T = pd.DataFrame(rows)')[0].replace("S2 = len(sys.argv) > 1 and sys.argv[1] == 'S2'", 'S2 = False'))
T = pd.DataFrame(rows).set_index('day')
J = O.join(T[['R', 'M']], rsuffix='_nq', how='inner')
print('ODM1 era-B days', len(O), 'matched with S&P', len(J), '| check M agrees with odm1 M sign', float((np.sign(J.M) == np.sign(J.M_nq)).mean()))
J['net_bp'] = J.net; J['grp'] = np.where(np.sign(J.R) == np.sign(J.M), 'ALIGNED', 'MARKET')
J['half'] = np.where(J.index.year <= 2022, '20-22', '23-25')
a, m = J[J.grp == 'ALIGNED'].net_bp, J[J.grp == 'MARKET'].net_bp
t_ = stats.ttest_ind(a, m, equal_var=False); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
print(f"ALIGNED n {len(a)} mean {a.mean():+.2f} bp | MARKET n {len(m)} mean {m.mean():+.2f} bp | one-sided p {p1:.3f}")
print('by half:', J.groupby(['half', 'grp']).net_bp.mean().round(2).unstack().to_dict('index'))
hv = J.groupby(['half', 'grp']).net_bp.mean().unstack()
print('PASS', bool(p1 < .05 and (hv.ALIGNED > hv.MARKET).all()))
