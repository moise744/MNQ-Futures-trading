"""v23.108 per reports/PREREG_ODM2_ERA_A_CHECK_V23_108.md."""
import glob, pickle
import numpy as np, pandas as pd
from scipy import stats

NY = 'America/New_York'
# era A opening quote volume (09:30-09:34) per day
X = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if '2012-01-01' <= f[-14:-4] < '2020-01-01':
        X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index()
X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY); X = X[~X.index.duplicated()]
op = X.between_time('09:30', '09:34')
vol5 = op.groupby(op.index.date).v.sum(); vol5.index = pd.to_datetime(vol5.index)
rel = vol5 / vol5.shift(1).rolling(20).mean()

T = pd.read_csv('reports/odm1_trades.csv', parse_dates=['day'])
A = T[T.era == 'A'].copy().sort_values('day').reset_index(drop=True)
A['rel'] = A.day.map(rel)
q = A.rel.shift(1).rolling(250, min_periods=120)
A['hi'] = A.rel > q.quantile(2 / 3)
A = A.dropna(subset=['rel']).copy()
A = A[A.rel.shift(1).rolling(250, min_periods=120).count().notna() | True]
A['sub'] = np.where(A.day.dt.year <= 2015, '12-15', '16-19')
valid = A[A.rel.notna() & A.hi.notna()]
cut_ok = A.rel.shift(1).rolling(250, min_periods=120).quantile(2 / 3).notna()
V = A[cut_ok.values]
hi, rest = V[V.hi], V[~V.hi]
print(f"era A ODM1 trades with a causal volume tercile: {len(V)} (high {len(hi)}, low+mid {len(rest)})")
for s, g in V.groupby('sub'):
    print(f"   {s}: HIGH {g[g.hi].net.mean():+.2f} bp (n {int(g.hi.sum())}) | LOW+MID {g[~g.hi].net.mean():+.2f} (n {int((~g.hi).sum())}) | diff {g[g.hi].net.mean() - g[~g.hi].net.mean():+.2f}")
t = stats.ttest_ind(hi.net, rest.net, equal_var=False)
subs_ok = all(g[~g.hi].net.mean() > 0 and (g[g.hi].net.mean() - g[~g.hi].net.mean()) < 0 for _, g in V.groupby('sub'))
print(f"pooled: HIGH {hi.net.mean():+.2f} vs LOW+MID {rest.net.mean():+.2f} (diff p {t.pvalue:.3f}) -> ODM2 era-A PASS {bool(hi.net.mean() < rest.net.mean() and subs_ok)}")

# ODM1 per year, both eras
print('\nODM1 per year (net bp, win%):')
for y, g in T.groupby(T.day.dt.year):
    print(f"   {y}: {g.net.mean():+6.2f} bp  win {(g.net > 0).mean():.0%}  n {len(g)}")
print(f"positive years: {(T.groupby(T.day.dt.year).net.mean() > 0).sum()} of {T.day.dt.year.nunique()}")

# PSR / DSR on per-trade returns
r = T.net.values; n = len(r); sr = r.mean() / r.std(ddof=1); sk = stats.skew(r); ku = stats.kurtosis(r, fisher=False)
def psr(sr0):
    return stats.norm.cdf((sr - sr0) * np.sqrt(n - 1) / np.sqrt(1 - sk * sr + (ku - 1) / 4 * sr ** 2))
def sr0_for(N):          # expected max Sharpe of N independent trials (Bailey & Lopez de Prado), per-trade units
    g = 0.5772156649; v = 1.0 / (n - 1)
    return np.sqrt(v) * ((1 - g) * stats.norm.ppf(1 - 1 / N) + g * stats.norm.ppf(1 - 1 / (N * np.e)))
print(f"\nper-trade Sharpe {sr:.4f} (n {n}, skew {sk:.2f}, kurtosis {ku:.1f})")
print(f"PSR vs 0: {psr(0):.4f} | DSR (N=18): {psr(sr0_for(18)):.4f} | DSR (N=162): {psr(sr0_for(162)):.4f}")
rng = np.random.default_rng(108); bs = [rng.choice(r, n).mean() for _ in range(5000)]
print(f"bootstrap 95% CI of mean net bp: [{np.percentile(bs, 2.5):+.2f}, {np.percentile(bs, 97.5):+.2f}]")
