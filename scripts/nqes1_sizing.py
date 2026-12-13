"""v23.178 per reports/PREREG_NQES1_SIZING_V23_178.md."""
import numpy as np, pandas as pd
Z = pd.read_csv('reports/small_stop_be_trail_v23_171.csv', parse_dates=['day']); N = Z[(Z.strat == 'NQES1') & (Z['var'] == 'BASE_nostop')].copy()
N['D'] = 4 * N.Rn; N['x'] = N.net / N.D; N['xr'] = (N.net - 1.0) / N.D
SCH = [('$4', 4.0, None), ('$10', 10.0, None)] + [(f'{int(f * 100)}%', None, f) for f in (0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.08, 0.10)]
res = {}
for st, era in (('sel', 'A'), ('val', 'B')):
    E = N[N.set == st]; print(f"era {era}: trades {len(E)}, mean {E.x.mean():+.3f}D, worst {E.x.min():+.2f}D, best {E.x.max():+.2f}D, median D {E.D.median():.1f} bp")
    fs = np.linspace(0.005, 0.4, 80); g = [np.mean(np.log1p(np.clip(f * E.x.values, -0.999, None))) for f in fs]; print(f"  Kelly per D: {fs[int(np.argmax(g))]:.1%}")
    for col in ('x', 'xr'):
        M = [g_[col].values for _, g_ in E.groupby(E.day.dt.to_period('M'))]
        for name, fx, fr in SCH:
            rng = np.random.default_rng(178); ends = []; dead_n = 0
            for _ in range(10000):
                eq = 200.0; dead = False
                for _m in range(36):
                    for x in M[rng.integers(len(M))]:
                        eq += min(fx if fx else fr * eq, eq) * x
                        if eq <= 50: dead = True; break
                    if dead: break
                ends.append(eq); dead_n += dead
            e = np.array(ends); res[(era, col, name)] = (np.median(e), np.percentile(e, 10), np.percentile(e, 90), (e < 200).mean(), dead_n / 10000)
for era in ('A', 'B'):
    for col in ('x', 'xr'):
        print(f"\nera {era}, {'backtest' if col == 'x' else 'realistic (-1 bp)'} edge, 36 months from $200: scheme | median | 10% worst | 10% best | P(end<$200) | P(<=$50)")
        for name, _, _ in SCH:
            m, lo, hi, pl, pr = res[(era, col, name)]; print(f"  {name:4s} | ${m:6.0f} | ${lo:5.0f} | ${hi:6.0f} | {pl:4.0%} | {pr:5.1%}")
ok = [n for n, _, _ in SCH if res[('A', 'x', n)][4] <= 0.05]; pick = max(ok, key=lambda n: res[('A', 'x', n)][0])
v, v10, vr = res[('B', 'x', pick)], res[('B', 'x', '$10')], res[('B', 'xr', pick)]
print(f"\nSELECTED on era A: {pick} | era B: median ${v[0]:.0f} vs $10 ${v10[0]:.0f}, P(<=$50) {v[4]:.1%} -> PASS {bool(v[0] >= v10[0] and v[4] <= 0.05)} | realistic: median ${vr[0]:.0f}, P(<=$50) {vr[4]:.1%}")
d = N[N.set == 'val'].D.median() / 1e4; print(f"feasibility: at 5% of $200 = $10 per D ({d * 1e4:.1f} bp), notional per leg about ${10 / d:,.0f}")
