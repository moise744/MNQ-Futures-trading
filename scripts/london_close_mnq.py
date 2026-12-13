"""London close -> MNQ, per reports/PREREG_LONDON_CLOSE_V23_42.md (2020-2025)."""
import pickle
import numpy as np, pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
NY = 'America/New_York'
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
keys = sorted(k for k in D if pd.Timestamp('2020-01-01').date() <= k < pd.Timestamp('2026-01-01').date())
def row(k, tl):
    g = D[k]; c = g.close; o = g.open.iloc[0]
    a = c.get(tl - pd.Timedelta(minutes=1)); b = c.get(tl); e = c.get(tl + pd.Timedelta(minutes=60))
    return None if None in (a, b, e) else (a - o, e - b)
R = []
for k in keys:
    tl = pd.Timestamp(f'{k} 16:30', tz='Europe/London').tz_convert(NY)
    fixed = pd.Timestamp(f'{k} 11:30', tz=NY); plac = pd.Timestamp(f'{k} 13:30', tz=NY)
    r1, r2, r3 = row(k, tl), row(k, fixed), row(k, plac)
    if None in (r1, r2, r3): continue
    R.append(dict(day=pd.Timestamp(k), mis=tl.hour * 60 + tl.minute != 690, pre=r1[0], post=r1[1], pre_f=r2[0], post_f=r2[1], pre_p=r3[0], post_p=r3[1]))
X = pd.DataFrame(R); X['half'] = np.where(X.day.dt.year <= 2022, 'H1', 'H2')
print('days', len(X), '| mismatch-week days', X.mis.sum())
def slope(Z, a, b):
    m = sm.OLS(Z[b], sm.add_constant(Z[a] / X[a].std())).fit(cov_type='HAC', cov_kwds={'maxlags': 5}); return m.params.iloc[1], m.pvalues.iloc[1]
s, p1 = slope(X, 'pre', 'post')
print(f'L1 POST ~ PRE: slope {s:+.2f} pt/SD (p {p1:.3f}) | halves', {h: round(slope(g, "pre", "post")[0], 2) for h, g in X.groupby("half")},
      '| years', {y: round(slope(g, "pre", "post")[0], 1) for y, g in X.groupby(X.day.dt.year)})
sg = np.sign(slope(X[X.half == 'H1'], 'pre', 'post')[0]); net = sg * np.sign(X.pre) * X.post - 1.5
p2 = stats.ttest_1samp(net[X.half == 'H2'], 0).pvalue
print(f'L2 trade (sign {sg:+.0f} from H1): H1 {net[X.half == "H1"].mean():+.2f} | H2 {net[X.half == "H2"].mean():+.2f} (p {p2:.3f})')
print('Holm:', np.round(multipletests([p1, p2], method='holm')[1], 3))
M = X[X.mis]; print(f'falsification (a) mismatch days n={len(M)}: true T_L slope {slope(M, "pre", "post")[0]:+.2f} (p {slope(M, "pre", "post")[1]:.3f}) vs fixed 11:30 {slope(M, "pre_f", "post_f")[0]:+.2f} (p {slope(M, "pre_f", "post_f")[1]:.3f})')
print(f'falsification (b) 13:30 placebo slope {slope(X, "pre_p", "post_p")[0]:+.2f} (p {slope(X, "pre_p", "post_p")[1]:.3f})')
