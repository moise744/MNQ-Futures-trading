"""v23.197 per reports/PREREG_TURN_OF_MONTH_TWO_ERA_V23_197.md."""
import sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load

A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    days = [d for d in sorted(S) if not (era == 'A' and len(np.unique(S[d][3])) < 50)]
    s = pd.Series(days); ym = s.dt.to_period('M')
    pos_first = s.groupby(ym).cumcount() + 1                               # 1 = first session of the month
    last = s.groupby(ym).transform('max') == s
    for d, k, lst in zip(days, pos_first, last):
        o, c = S[d][0][0], S[d][3][-1]; g = (c / o - 1) * 1e4
        cost = 0.942 if era == 'A' else 1.5 / o * 1e4
        tom = -1 if lst else (k if k <= 3 else 0)
        rows.append(dict(era=era, day=d, g=g, net=g - cost, tom=tom, pts=c - o - 1.5))
Z = pd.DataFrame(rows); Z['is_tom'] = Z.tom != 0
Z['sub'] = pd.cut(Z.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['2012-15', '2016-19', '2020-22', '2023-25'])
print('boundary: sessions per era', Z.groupby('era').size().to_dict(), '| TOM share', Z.groupby('era').is_tom.mean().round(3).to_dict())
diff = Z.groupby(['sub', 'is_tom'], observed=True).g.mean().unstack(); diff['TOM-other'] = diff[True] - diff[False]
print('gross mean bp by sub-period:\n', diff.round(2).to_string())
print('by TOM position (gross bp, n):\n', Z.groupby(['era', 'tom']).g.agg(['mean', 'count']).round(2).to_string())
T = Z[Z.is_tom]; O = Z[~Z.is_tom]
c1 = all(T[T.era == e].net.mean() > 0 for e in 'AB'); c2 = (diff['TOM-other'] > 0).all()
p = stats.ttest_ind(T.g, O.g, equal_var=False, alternative='greater').pvalue; c3 = p < .05
rng = np.random.default_rng(197); pl = [Z.net.values[rng.choice(len(Z), len(T), replace=False)].mean() for _ in range(2000)]
c4 = T.net.mean() > np.percentile(pl, 95)
print(f"TOM net era A {T[T.era == 'A'].net.mean():+.2f} / era B {T[T.era == 'B'].net.mean():+.2f} bp; pooled {T.net.mean():+.2f} vs random 95th {np.percentile(pl, 95):+.2f}; "
      f"Welch p {p:.4f} | conditions {c1} {c2} {c3} {c4} -> {'PASS' if all((c1, c2, c3, c4)) else 'FAIL'}")
B_ = T[T.era == 'B']; yrs = 6
print(f"MNQ 2020-25, 1 micro: {len(B_) / yrs:.0f} trades/yr, mean ${2 * B_.pts.mean():+.2f}/trade, win {(B_.pts > 0).mean():.0%}, total ${2 * B_.pts.sum():+,.0f}")
