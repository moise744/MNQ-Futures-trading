"""CAA1 x FSV alignment, per reports/PREREG_CAA1_X_FSV_V23_44.md."""
import numpy as np, pandas as pd
from scipy import stats
L = pd.read_csv('reports/mnq_caa1_filtered_trade_log_2020_2025.csv', parse_dates=['trade_date'])
F = pd.read_csv('reports/finra_short_volume_sessions.csv', parse_dates=['day'])[['day', 'agg']]
L = L.merge(F, left_on='trade_date', right_on='day', how='left')
print('trades', len(L), '| with FSV state', L['agg'].notna().sum())
L = L.dropna(subset=['agg'])
L['al'] = ((L.direction == 'LONG') & (L['agg'] > 0)) | ((L.direction == 'SHORT') & (L['agg'] <= 0))
a, m = L[L.al].net_pnl_pts, L[~L.al].net_pnl_pts
p = stats.ttest_ind(a, m, equal_var=False, alternative='greater').pvalue
print(f'aligned {a.mean():+.2f} pt (n{len(a)}, win {(a > 0).mean():.2f}) vs misaligned {m.mean():+.2f} (n{len(m)}) | diff {a.mean() - m.mean():+.2f}, one-sided p {p:.3f}')
L['half'] = np.where(L.trade_date.dt.year <= 2022, 'H1', 'H2')
print('halves (aligned, misaligned):', {h: (round(g[g.al].net_pnl_pts.mean(), 2), round(g[~g.al].net_pnl_pts.mean(), 2)) for h, g in L.groupby('half')})
print('years aligned:', {y: round(g[g.al].net_pnl_pts.mean(), 2) for y, g in L.groupby(L.trade_date.dt.year)})
print('by direction:', {(d, bool(x)): round(g.net_pnl_pts.mean(), 2) for (d, x), g in L.groupby(['direction', 'al'])})
