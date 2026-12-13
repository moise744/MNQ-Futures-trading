"""v23.177 per reports/PREREG_ODM1T_STRENGTH_SIZING_V23_177.md."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
A, B = load(); M = {}
for era, S in (('A', A), ('B', B)):
    R = pd.DataFrame([dict(day=t['day'], r=net_bp(t, sim(t)) / (0.25 * t['adr']), s=bool(t['strong'])) for t in entries(S, era)[0]])
    print(f"era {era}: STRONG n {R.s.sum()} mean {R[R.s].r.mean():+.3f}R | normal n {(~R.s).sum()} mean {R[~R.s].r.mean():+.3f}R")
    M[era] = [list(zip(g.r.values, g.s.values)) for _, g in R.groupby(R.day.dt.to_period('M'))]
SCH = {'S0': (0.05, 0.05), 'T1': (0.08, 0.045), 'T2': (0.10, 0.04), 'T3': (0.05, 0.0)}


def run(months, sc, hc, rng, n_months=36):
    ends = []; dead_n = 0
    for _ in range(10000):
        eq = 200.0; dead = False
        for _m in range(n_months):
            for r, s in months[rng.integers(len(months))]:
                f = SCH[sc][0] if s else SCH[sc][1]
                eq += f * eq * (r - hc)
                if eq <= 50: dead = True; break
            if dead: break
        ends.append(eq); dead_n += dead
    e = np.array(ends); return np.median(e), np.percentile(e, 10), np.percentile(e, 90), (e < 200).mean(), dead_n / 10000


res = {}
for era in ('A', 'B'):
    for hc in (0.0, 0.06):
        print(f"\nera {era}, {'backtest' if hc == 0 else 'realistic'} edge, 36 months from $200: scheme | median | 10% worst | 10% best | P(end<$200) | P(<=$50)")
        for sc in SCH:
            res[(era, hc, sc)] = run(M[era], sc, hc, np.random.default_rng(177))
            m, lo, hi, pl, pr = res[(era, hc, sc)]; print(f"  {sc} | ${m:6.0f} | ${lo:5.0f} | ${hi:6.0f} | {pl:4.0%} | {pr:5.1%}")
beats = lambda era, sc, hc=0.0: res[(era, hc, sc)][0] > res[(era, hc, 'S0')][0] and res[(era, hc, sc)][4] <= res[(era, hc, 'S0')][4] + 0.01
ok = [sc for sc in ('T1', 'T2', 'T3') if beats('A', sc)]
print(f"\nera A schemes beating S0: {ok}")
for sc in ok: print(f"  {sc}: era B beats S0 = {beats('B', sc)} | realistic stress era B = {beats('B', sc, 0.06)}")
