"""v23.126 per reports/PREREG_VRP_STATE_TWO_ERA_V23_126.md."""
import sys
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
A, B = load()
V = pd.read_csv('data/cboe/VIX_History.csv', parse_dates=['DATE']).set_index('DATE').CLOSE; vidx = V.index
parts = []
for era, S in (('A', A), ('B', B)):
    days = [d for d in sorted(S) if not (era == 'A' and len(np.unique(S[d][3])) < 50)]
    di = pd.DatetimeIndex(days); cl = pd.Series([S[d][3][389] for d in days], index=di); op = pd.Series([S[d][0][0] for d in days], index=di)
    r = np.log(cl / cl.shift(1))
    if era == 'B': r[di.year != pd.Series(di).shift(1).dt.year.values] = np.nan
    rv = (r.rolling(20, min_periods=18).std() * np.sqrt(252) * 100).shift(1)            # closes up to d-1
    vix = [V.iloc[vidx.searchsorted(d) - 1] if vidx.searchsorted(d) > 0 else np.nan for d in di]
    D = pd.DataFrame({'day': di, 'era': era, 'vrp': np.array(vix) - rv.values, 'ret': ((cl / op - 1) * 1e4).values, 'op': op.values})
    D['cost'] = 0.942 if era == 'A' else 1.5 / D.op * 1e4
    D = D.dropna(subset=['vrp']).reset_index(drop=True)
    D['top'] = D.vrp > D.vrp.shift(1).rolling(250, min_periods=120).quantile(2 / 3); parts.append(D)
D = pd.concat(parts); D['sub'] = pd.cut(D.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
print('sessions', len(D), '| VRP median', round(D.vrp.median(), 2), '| boundary check: first era-A row', D.iloc[0][['day', 'vrp']].to_dict())
P, ok = {}, {}
rho, p = stats.spearmanr(D.vrp, D.ret); P['T1'] = p / 2 if rho > 0 else 1 - p / 2
sr = D.groupby('sub', observed=True).apply(lambda g: stats.spearmanr(g.vrp, g.ret)[0]).round(3); ok['T1'] = bool((sr > 0).all())
print(f"T1 rho {rho:+.4f} by sub {sr.to_dict()}")
D['net'] = D.ret - D.cost; X = D[D.top]
ex = (X.groupby('sub', observed=True).net.mean() - D.groupby('sub', observed=True).net.mean()).round(2)
t_ = stats.ttest_ind(X.net, D[~D.top].net, equal_var=False); P['T2'] = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
ok['T2'] = bool((ex > 0).all())
print(f"T2 top-tercile long n {len(X)} net {X.net.mean():+.2f} bp vs all-days long {D.net.mean():+.2f} | excess by sub {ex.to_dict()}")
for t, h in zip(P, multipletests(list(P.values()), method='holm')[1]): print(f"  {t}: Holm {h:.4f} PASS {ok[t] and h < .05}")
