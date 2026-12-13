"""v23.97 per reports/PREREG_EOD_REVERSAL_TWO_ERA_V23_97.md: last-half-hour pressure -> next-day reversal, two-era."""
import sys
import numpy as np, pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
sys.path.insert(0, 'scripts')
from two_era_rule_library import load

A, B = load()


def build(S, era):
    days = sorted(S); rows = []
    for d0, d1 in zip(days[:-1], days[1:]):
        if (d1 - d0).days > 5:                               # skip long data gaps
            continue
        o0, h0, l0, c0 = S[d0]; o1, h1, l1, c1 = S[d1]
        bp = lambda a, b: (b / a - 1) * 1e4
        rows.append(dict(day=d1, E=bp(c0[359], c0[389]), Ep=bp(c0[329], c0[359]), ctrl=bp(o0[0], c0[359]),
                         R1=bp(c0[389], o1[0]), R2=bp(o1[1], c1[29]), R3=bp(o1[1], c1[389]), ep=o1[1],
                         cost=0.942 if era == 'A' else 1.5 / o1[1] * 1e4))
    T = pd.DataFrame(rows); T['era'] = era
    q = T.E.shift(1)
    T['hi'] = T.E > q.rolling(250, min_periods=120).quantile(2 / 3)
    T['lo'] = T.E < q.rolling(250, min_periods=120).quantile(1 / 3)
    return T


T = pd.concat([build(A, 'A'), build(B, 'B')], ignore_index=True)
T['sub'] = pd.cut(T.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
print(f"pairs {len(T)} (A {int((T.era == 'A').sum())}, B {int((T.era == 'B').sum())})")
# boundary check: one row by hand
r = T.iloc[300]; print('boundary row', r.day.date(), 'E', round(r.E, 2), 'R3', round(r.R3, 2))
res = {}
for o in ('R1', 'R2', 'R3'):
    rho, p = stats.spearmanr(T.E, T[o]); p1 = p / 2 if rho < 0 else 1 - p / 2
    subs = T.groupby('sub', observed=True).apply(lambda g: stats.spearmanr(g.E, g[o])[0]).round(3).to_dict()
    X = sm.add_constant(T[['E', 'ctrl']]); m = sm.OLS(T[o], X).fit(cov_type='HAC', cov_kwds={'maxlags': 5})
    plac = stats.spearmanr(T.Ep, T[o])[0]
    res[o] = p1
    print(f"{o}: rho {rho:+.4f} one-sided p {p1:.4f} | by sub {subs} | E coef {m.params.E:+.4f} (HAC p {m.pvalues.E:.3f}) ctrl {m.params.ctrl:+.4f} | placebo E' rho {plac:+.4f}")
h = multipletests([res['R2'], res['R3']], method='holm')[1]
print(f"Holm (R2, R3): {h.round(4)}")
for o in ('R2', 'R3'):
    X = T[(T.hi | T.lo)].copy(); X['dir'] = np.where(X.hi, -1, 1)
    X['net'] = X.dir * X[o] - X.cost
    print(f"TRADE fade {o}: n {len(X)} net {X.net.mean():+.2f} bp | by sub {X.groupby('sub', observed=True).net.mean().round(2).to_dict()} | "
          f"$ per trade era B (1 micro) {(X[X.era == 'B'].net / 1e4 * X[X.era == 'B'].ep * 2).mean():+.2f}")
T.to_csv('reports/eod_reversal_two_era.csv', index=False)
