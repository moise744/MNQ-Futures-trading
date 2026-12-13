"""v23.116 per reports/PREREG_TEN_DOLLAR_RISK_V23_116.md. MNQ, 5-point ($10) stop, big-winner exits; ODM1 entries vs random direction."""
import sys
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
sys.path.insert(0, 'scripts')
from two_era_rule_library import load

E0, RPT, COST = 5, 5.0, 1.5
EX = {'T2R': ('T', 2), 'T3R': ('T', 3), 'T5R': ('T', 5), 'T10R': ('T', 10), 'trail@2R-2R': ('TR', 2), 'stop only': ('S', None),
      'BE@2R': ('BE', 2), 'trail@1R-1R': ('TR', 1), 'half@2R+BE': ('H', 2)}


def sim(a, d, kind, k):
    o, h, l, c = a; ep = o[E0]; sp = ep - d * RPT; tp = ep + d * k * RPT if kind in ('T', 'H') else None
    best = ep; half = None; act = False
    for i in range(E0, 390):
        lo = l[i] if d > 0 else h[i]; hi = h[i] if d > 0 else l[i]
        if d * (lo - sp) <= 0:
            x = sp if d * (o[i] - sp) > 0 else o[i]
            return d * (x - ep) if half is None else 0.5 * half + 0.5 * d * (x - ep)
        if tp is not None and d * (hi - tp) > 0:
            if kind == 'H': half = k * RPT; tp = None; sp = ep
            else: return k * RPT
        best = c[i] if d * (c[i] - best) > 0 else best
        if kind == 'BE' and d * (c[i] - ep) >= k * RPT and d * (sp - ep) < 0: sp = ep
        if kind == 'TR':
            if d * (c[i] - ep) >= k * RPT: act = True
            if act and d * (best - k * RPT - sp) > 0: sp = best - k * RPT
    x = c[389]
    return d * (x - ep) if half is None else 0.5 * half + 0.5 * d * (x - ep)


_, B = load(); days = sorted(B)
ms = [(B[d][3][4] / B[d][0][0] - 1) * 1e4 for d in days]
cut = pd.Series(np.abs(ms)).shift(1).rolling(250, min_periods=120).quantile(2 / 3).values
T = [(d, np.sign(m)) for d, m, q in zip(days, ms, cut) if abs(m) > q and m != 0]
print('ODM1 entries era B', len(T), '| boundary: stop-only first trade pts', round(sim(B[T[0][0]], T[0][1], 'S', None), 2))
rng = np.random.default_rng(116); res, P = [], {}
for nm, (kind, k) in EX.items():
    x = np.array([sim(B[d], dr, kind, k) for d, dr in T]) - COST; usd = 2 * x
    sims = [np.mean([sim(B[d], r, kind, k) for (d, _), r in zip(T, rng.choice([-1, 1], len(T)))]) - COST for _ in range(200)]
    h1 = np.array([dd.year <= 2022 for dd, _ in T])
    t_ = stats.ttest_1samp(x, 0); P[nm] = t_.pvalue / 2 if t_.statistic > 0 else 1.0
    L = 0; m = 0
    for v in x: m = m + 1 if v <= 0 else 0; L = max(L, m)
    eq = np.cumsum(usd)
    res.append(dict(exit=nm, usd_trade=usd.mean(), half1=usd[h1].mean(), half2=usd[~h1].mean(), win=(x > 0).mean(),
                    avg_win=usd[x > 0].mean(), avg_loss=usd[x <= 0].mean(), streak=L, maxDD=(eq - np.maximum.accumulate(eq)).min(),
                    rand95=2 * np.percentile(sims, 95), usd_year=usd.sum() / 6))
R = pd.DataFrame(res); R['holm'] = multipletests([P[k] for k in R.exit], method='holm')[1]
R['PASS'] = (R.half1 > 0) & (R.half2 > 0) & (R.usd_trade > R.rand95) & (R.holm < .05)
pd.set_option('display.width', 250); print(R.round(2).to_string(index=False))
