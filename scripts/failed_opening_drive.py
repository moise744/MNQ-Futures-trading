"""v23.125 per reports/PREREG_FAILED_OPENING_DRIVE_V23_125.md."""
import sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    days = sorted(S); ms = [(S[d][3][4] / S[d][0][0] - 1) * 1e4 for d in days]
    cut = pd.Series(np.abs(ms)).shift(1).rolling(250, min_periods=120).quantile(2 / 3).values
    for d, m, q in zip(days, ms, cut):
        o, h, l, c = S[d]
        if era == 'A' and len(np.unique(c)) < 50: continue                     # v23.122 frozen-quote check
        if not (abs(m) > q) or m == 0: continue
        dr = np.sign(m); fail = next((i for i in range(5, 15) if dr * (c[i] - o[0]) < 0), None)
        cost = 0.942 if era == 'A' else 1.5 / o[5] * 1e4
        odm = dr * (c[389] / o[5] - 1) * 1e4 - cost
        if fail is None: rows.append(dict(day=pd.Timestamp(d), era=era, fail=False, odm=odm)); continue
        ep = o[fail + 1]; rows.append(dict(day=pd.Timestamp(d), era=era, fail=True, odm=odm, fwd=(c[389] / ep - 1) * 1e4,
                                           net=-dr * (c[389] / ep - 1) * 1e4 - cost, cost=cost, minute=fail))
T = pd.DataFrame(rows); T['sub'] = pd.cut(T.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
F = T[T.fail]
print(f"ODM1-state days {len(T)} | failures {len(F)} ({len(F) / len(T):.0%}) | by era {F.groupby('era').size().to_dict()}")
t_ = stats.ttest_1samp(F.net, 0); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
rng = np.random.default_rng(125); sims = [(rng.choice([-1, 1], len(F)) * F.fwd - F.cost).mean() for _ in range(1000)]
sub = F.groupby('sub', observed=True).net.mean().round(2)
print(f"FADE after failure: net {F.net.mean():+.2f} bp, median {F.net.median():+.1f}, win {(F.net > 0).mean():.0%}, one-sided p {p1:.4f} | by sub {sub.to_dict()} | placebo95 {np.percentile(sims, 95):+.2f}")
print('PASS', bool(p1 < .05 and (sub > 0).all() and F.net.mean() > np.percentile(sims, 95)))
print(f"descriptive: ODM1 follow on failure days {F.odm.mean():+.2f} bp vs non-failure days {T[~T.fail].odm.mean():+.2f} bp")
