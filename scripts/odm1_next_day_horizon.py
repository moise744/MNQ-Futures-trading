"""v23.118 per reports/PREREG_ODM1_NEXT_DAY_HORIZON_V23_118.md."""
import sys
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    days = sorted(S); ms = [(S[d][3][4] / S[d][0][0] - 1) * 1e4 for d in days]
    cut = pd.Series(np.abs(ms)).shift(1).rolling(250, min_periods=120).quantile(2 / 3).values
    for i, (d, m, q) in enumerate(zip(days, ms, cut)):
        if not (abs(m) > q) or m == 0 or i + 1 >= len(days): continue
        n = days[i + 1]
        if (n - d).days > 4 or (era == 'B' and n.year != d.year): continue
        c0, o1, c1 = S[d][3][389], S[n][0][0], S[n][3][389]; dr = np.sign(m)
        cost = 0.942 if era == 'A' else 1.5 / c0 * 1e4
        rows.append(dict(day=d, era=era, H1=dr * (o1 / c0 - 1) * 1e4, H2=dr * (c1 / o1 - 1) * 1e4, H3=dr * (c1 / c0 - 1) * 1e4, cost=cost))
T = pd.DataFrame(rows); T['sub'] = pd.cut(T.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
print('ODM1 days with a next session:', len(T), T.groupby('era').size().to_dict())
P = {}
for k in ('H1', 'H2', 'H3'):
    t_ = stats.ttest_1samp(T[k], 0); P[k] = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
    sub = T.groupby('sub', observed=True)[k].mean().round(2).to_dict(); net = (T[k] - T.cost).mean()
    print(f"{k}: gross {T[k].mean():+.2f} bp (p two-sided {t_.pvalue:.3f}) | by sub {sub} | trade net {net:+.2f} bp")
h = multipletests(list(P.values()), method='holm')[1]
for k, hp in zip(P, h):
    sub = T.groupby('sub', observed=True)[k].mean()
    print(f"  {k}: Holm one-sided {hp:.3f} PASS {bool((sub > 0).all() and hp < .05)} | consistent reversal {bool((sub < 0).all())}")
