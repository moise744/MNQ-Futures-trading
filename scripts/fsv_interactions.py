"""FINRA short-volume state x event interactions, per reports/PREREG_FSV_INTERACTIONS_V23_26.md (MNQ 2020-2025; S2 untouched)."""
import numpy as np, pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
X = pd.read_csv('reports/finra_short_volume_sessions.csv', parse_dates=['day']).sort_values('day').reset_index(drop=True)
X['z'] = X['agg']
X['cut'] = X.z.shift(1).rolling(250, min_periods=120).quantile(2 / 3)       # causal top-tercile cut
X['high'] = X.z > X.cut
X['half'] = np.where(X.day.dt.year <= 2022, 'H1', 'H2')
Z = X.dropna(subset=['cut'])
ps = []
# I1
gd = Z[Z.w0 < 0]; a = gd[gd.high].w1 - 1.5; b = gd[~gd.high].w1 - 1.5
p1 = stats.ttest_1samp(a, 0, alternative='greater').pvalue; ps.append(p1)
print(f'I1 high-AGG & overnight down: long net {a.mean():+.2f} (n{len(a)}, p {p1:.3f}, win {(a > 0).mean():.2f}) | other overnight-down days {b.mean():+.2f} (n{len(b)}) | diff p {stats.ttest_ind(a, b, equal_var=False).pvalue:.3f}')
print('   by half:', {h: (round(g[g.high].w1.mean() - 1.5, 1), round(g[~g.high].w1.mean() - 1.5, 1)) for h, g in gd.groupby('half')},
      '| years high:', {y: round(g[g.high].w1.mean() - 1.5, 1) for y, g in gd.groupby(gd.day.dt.year)})
# I2
D = pd.DataFrame({'z': X.z, 'w0': X.w0 / X.w0.std()}); D['zx'] = D.z * D.w0
m = sm.OLS(X.w1, sm.add_constant(D)).fit(cov_type='HAC', cov_kwds={'maxlags': 5}); ps.append(m.pvalues.zx / 2 if m.params.zx < 0 else 1 - m.pvalues.zx / 2)
print(f'I2 W1 ~ z + W0 + z*W0: d={m.params.zx:+.2f} (one-sided p {ps[-1]:.3f}); b={m.params.z:+.2f}, c={m.params.w0:+.2f} | halves d:',
      {h: round(sm.OLS(X.w1[g.index], sm.add_constant(D.loc[g.index])).fit().params.zx, 2) for h, g in X.groupby('half')})
# I3
L = pd.read_csv('reports/mbo_d2n_trade_log_full_2020_2026.csv', parse_dates=['breakdown_date', 'entry_date']); L = L[L.entry_date < '2026-01-01']
L = L.merge(X[['day', 'z']], left_on='entry_date', right_on='day', how='left')   # session row d+1 carries the FINRA z of day d (= breakdown day)
pos, neg = L[L.z > 0].net_pts, L[L.z <= 0].net_pts
p3 = stats.ttest_ind(pos, neg, equal_var=False, alternative='greater').pvalue; ps.append(p3)
print(f'I3 D2N net: z>0 {pos.mean():+.1f} (n{len(pos)}) vs z<=0 {neg.mean():+.1f} (n{len(neg)}), one-sided p {p3:.3f} | unmatched {L.z.isna().sum()}')
print('   by half:', {h: (round(g[g.z > 0].net_pts.mean(), 1), round(g[g.z <= 0].net_pts.mean(), 1)) for h, g in L.groupby(np.where(L.entry_date.dt.year <= 2022, 'H1', 'H2'))})
print('Holm:', np.round(multipletests(ps, method='holm')[1], 3))
