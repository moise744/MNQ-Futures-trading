"""v23.175 per reports/PREREG_ODM1T_FRACTION_V23_175.md."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
A, B = load(); R = {}
for era, S in (('A', A), ('B', B)):
    T = entries(S, era)[0]
    R[era] = pd.DataFrame([dict(day=t['day'], r=net_bp(t, sim(t)) / (0.25 * t['adr'])) for t in T])
    print(f"era {era}: trades {len(R[era])}, mean {R[era].r.mean():+.3f}R, win {(R[era].r > 0).mean():.0%}, worst {R[era].r.min():+.2f}R, best {R[era].r.max():+.1f}R")
SCH = [('$4', 4.0, None), ('$10', 10.0, None)] + [(f'{int(f * 100)}%', None, f) for f in (0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.08, 0.10)]


def mc(r_by_month, fixed, frac, hc, n_tr=246, paths=10000, seed=0):
    rng = np.random.default_rng(seed); ends = np.empty(paths); ruin = 0
    for k in range(paths):
        eq = 200.0; n = 0; dead = False
        while n < n_tr and not dead:
            for r in r_by_month[rng.integers(len(r_by_month))]:
                risk = min(fixed if fixed else frac * eq, eq); eq += risk * (r - hc); n += 1
                if eq <= 50: dead = True; break
                if n >= n_tr: break
        ends[k] = eq; ruin += dead
    return np.median(ends), np.percentile(ends, 10), np.percentile(ends, 90), (ends < 200).mean(), ruin / paths


res = {}
for era in ('A', 'B'):
    M = [g.r.values for _, g in R[era].groupby(R[era].day.dt.to_period('M'))]
    for hc in (0.0, 0.06):
        for name, fx, fr in SCH: res[(era, hc, name)] = mc(M, fx, fr, hc, seed=hash((era, hc, name)) % 2**32)
    fs = np.linspace(0.005, 0.30, 60); g = [np.mean(np.log1p(np.clip(f * R[era].r.values, -0.999, None))) for f in fs]
    print(f"era {era}: Kelly fraction f* = {fs[int(np.argmax(g))]:.1%} of equity per 1R (half-Kelly {fs[int(np.argmax(g))] / 2:.1%})")
for era in ('A', 'B'):
    for hc in (0.0, 0.06):
        print(f"\nera {era}, {'backtest' if hc == 0 else 'realistic'} edge, 3 years from $200: scheme | median | 10% worst | 10% best | P(end<$200) | P(<=$50)")
        for name, _, _ in SCH:
            m, lo, hi, pl, pr = res[(era, hc, name)]; print(f"  {name:4s} | ${m:7.0f} | ${lo:6.0f} | ${hi:7.0f} | {pl:5.0%} | {pr:5.1%}")
ok = [n for n, _, _ in SCH if res[('A', 0.0, n)][4] <= 0.05]
pick = max(ok, key=lambda n: res[('A', 0.0, n)][0])
vb, v10 = res[('B', 0.0, pick)], res[('B', 0.0, '$10')]; vr = res[('B', 0.06, pick)]
print(f"\nSELECTED on era A: {pick} | era B backtest: median ${vb[0]:.0f} vs $10 ${v10[0]:.0f}, P(<=$50) {vb[4]:.1%} -> PASS {bool(vb[0] >= v10[0] and vb[4] <= 0.05)} | realistic stress: median ${vr[0]:.0f}, P(<=$50) {vr[4]:.1%}")
