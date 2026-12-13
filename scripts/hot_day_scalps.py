"""v23.203 per reports/PREREG_HOT_DAY_SCALPS_V23_203.md: repeated breakout scalps on hot (ODM1-signal) days vs ordinary days."""
import sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
TICK, W, T_MAX, LAST = 0.25, 5, 15, 149


def scalps(a, d, era):
    o, h, l, c = a
    O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
    out = []; i = W + 4                                              # first trigger bar can be 09:34 at the earliest -> entry 09:35
    i = max(i, 4)
    while i < LAST:
        if C[i] > H[i - W:i].max():
            e = O[i + 1]; stop = L[i - W + 1:i + 1].min() - TICK; r = e - stop
            if r > TICK:
                tgt = e + 2 * r; x = None; j = i + 1
                while j <= min(i + T_MAX, len(C) - 1):
                    if L[j] <= stop: x = min(O[j], stop); break
                    if H[j] >= tgt: x = max(O[j], tgt); break
                    j += 1
                if x is None: j = min(i + T_MAX, len(C) - 1); x = C[j]
                cost = (0.942 / 1e4 * abs(e)) if era == 'A' else 1.5
                out.append(((x - e - cost) / r, (x - e) / r, x - e - cost, cost / r))
                i = j + 1; continue
        i += 1
    return out


def boundary():                                                       # hand-built day: steady uptrend, breakout -> target hit
    n = 390; c = np.r_[np.linspace(100, 101, 10), np.linspace(101.2, 130, n - 10)]
    o = np.r_[100, c[:-1]]; h = np.maximum(o, c) + 0.05; l = np.minimum(o, c) - 0.05
    tr = scalps((o, h, l, c), 1, 'B'); assert len(tr) > 0 and all(np.isfinite([t[0] for t in tr]))
    print(f'boundary: hand-built trend day -> {len(tr)} scalps, first {tr[0][0]:+.2f}R net')


boundary()
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    days = sorted(S); ms = []; valid = []
    for d in days:
        o, h, l, c = S[d]; ms.append((c[4] / o[0] - 1) * 1e4); valid.append(not (era == 'A' and len(np.unique(c)) < 50))
    q = pd.Series(np.abs(ms)).shift(1).rolling(250, min_periods=120).quantile(2 / 3).values
    for d, m, qq, ok in zip(days, ms, q, valid):
        if not ok or np.isnan(qq) or m == 0: continue
        grp = 'HOT' if abs(m) > qq else 'CTRL'
        for net, gross, pts, cR in scalps(S[d], np.sign(m), era):
            rows.append(dict(era=era, day=d, grp=grp, R=net, G=gross, pts=pts, cR=cR))
Z = pd.DataFrame(rows); Z['sub'] = pd.cut(Z.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['2012-15', '2016-19', '2020-22', '2023-25'])
for (era, grp), g in Z.groupby(['era', 'grp']):
    nd = g.day.nunique(); w = g.R > 0
    print(f"era {era} {grp:4s}: {len(g)} scalps on {nd} days ({len(g)/nd:.1f}/day) | net {g.R.mean():+.3f}R (gross {g.G.mean():+.3f}R, cost {g.cR.mean():.3f}R) | "
          f"win {w.mean():.0%}, avg win {g.R[w].mean():+.2f}R / loss {g.R[~w].mean():+.2f}R" + (f" | 1 micro: ${2*g.pts.mean():+.2f}/scalp, ${2*g.pts.sum()/nd:+.2f}/day" if era == 'B' else ''))
print('\nHOT net R by sub-period:', Z[Z.grp == 'HOT'].groupby('sub', observed=True).R.mean().round(3).to_dict())
print('CTRL net R by sub-period:', Z[Z.grp == 'CTRL'].groupby('sub', observed=True).R.mean().round(3).to_dict())
H = Z[Z.grp == 'HOT']; C_ = Z[Z.grp == 'CTRL']
c1 = all(H[H.era == e].R.mean() > 0 for e in 'AB'); c2 = (H.groupby('sub', observed=True).R.mean() > 0).sum() >= 3
c3 = all(H[H.era == e].R.mean() > C_[C_.era == e].R.mean() for e in 'AB')
daily = H.groupby('day').R.sum(); p = stats.ttest_1samp(daily, 0, alternative='greater').pvalue; c4 = p < .05
print(f"day-clustered HOT daily R mean {daily.mean():+.3f} (p {p:.4f}) | conditions {c1} {c2} {c3} {c4} -> {'PASS' if all((c1, c2, c3, c4)) else 'FAIL'}")
