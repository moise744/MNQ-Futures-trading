"""v23.81 one-shot, per reports/PREREG_ICOR_MECHANISM_S4_V23_81.md"""
import numpy as np, pandas as pd
from scipy import stats
N = pd.read_csv('data/sealed_s4/fred_nasdaq100.csv'); N.columns = ['d', 'v']; N['d'] = pd.to_datetime(N.d); N['v'] = pd.to_numeric(N.v, errors='coerce')
N = N.dropna().set_index('d').v; ret = (N / N.shift(1) - 1) * 1e4
C = pd.read_csv('data/cboe_corr/COR3M.csv'); C['DATE'] = pd.to_datetime(C.DATE); C = C.set_index('DATE').CLOSE.astype(float)
Z = (C - C.shift(1).rolling(250, min_periods=200).mean()) / C.shift(1).rolling(250, min_periods=200).std()
rows = []
for d in ret.index:
    zp = Z[Z.index < d]                                   # prior calendar date or earlier (first-known 16:15 ET)
    if len(zp) and not np.isnan(zp.iloc[-1]) and not np.isnan(ret[d]): rows.append(dict(day=d, z=zp.iloc[-1], zsrc=zp.index[-1], r=ret[d]))
S = pd.DataFrame(rows); S = S[(S.day >= '2007-01-01') & (S.day < '2012-01-01')].reset_index(drop=True)
assert (S.zsrc < S.day).all(); print('boundary: all z dated before the return day; first', S.day.iloc[0].date(), '<-', S.zsrc.iloc[0].date())
rho, p = stats.spearmanr(S.z, S.r); print(f'M1 n {len(S)} rho {rho:+.4f} two-sided p {p:.4f} one-sided p {p / 2 if rho > 0 else 1 - p / 2:.4f} -> {"PASS" if rho > 0 and p / 2 < .05 else "FAIL"}')
S['hi'] = S.z > S.z.shift(1).rolling(250, min_periods=120).quantile(2 / 3); S['lo'] = S.z < S.z.shift(1).rolling(250, min_periods=120).quantile(1 / 3)
print(f"top tercile {S[S.hi].r.mean():+.2f} bp (n {S.hi.sum()}) bottom {S[S.lo].r.mean():+.2f} (n {S.lo.sum()}) all {S.r.mean():+.2f}")
print('rho by year', {y: round(stats.spearmanr(g.z, g.r)[0], 3) for y, g in S.groupby(S.day.dt.year)})
print('top-minus-bottom by year', {y: round(g[g.hi].r.mean() - g[g.lo].r.mean(), 1) for y, g in S.groupby(S.day.dt.year)})
