"""v23.187 per reports/PREREG_TADD2_V23_187.md."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, E0, END


def run(t, max_adds):
    o, h, l, c = t['a']; d = t['dir']; ep = o[E0]
    O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
    R = 0.25 * t['adr'] / 1e4 * ep; e0 = O[E0]; stop = e0 - R; best = e0; units = [e0]; pending = False
    for i in range(E0, END + 1):
        if pending: units.append(O[i]); pending = False
        if L[i] <= stop: x = min(O[i], stop); break
        best = max(best, C[i]); stop = max(stop, best - R)
        k = len(units)
        if k <= max_adds and not pending and C[i] >= e0 + k * R and i < END: pending = True
    else:
        x = C[END]
    cost = (0.942 / 1e4 * ep) if t['era'] == 'A' else 1.5
    return sum((x - u - cost) / R for u in units), len(units)


A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    for t in entries(S, era)[0]:
        r1, n1 = run(t, 1); r2, n2 = run(t, 2); rows.append(dict(era=era, day=t['day'], a1=r1, n1=n1, a2=r2, n2=n2))
Z = pd.DataFrame(rows)


def mc(g, col, ncol, f, hc):
    x = g[col].values - hc * g[ncol].values; months = [x[i] for i in g.groupby(g.day.dt.to_period('M')).indices.values()]
    rng = np.random.default_rng(187); ends = []; dead = 0
    for _ in range(10000):
        e = 200.0; dd = False
        for _m in range(36):
            for r in months[rng.integers(len(months))]:
                e += f * e * r
                if e <= 50: dd = True; break
            if dd: break
        ends.append(e); dead += dd
    return np.median(ends), np.percentile(ends, 10), np.percentile(ends, 90), dead / 10000


fa = 0.05 / Z[Z.era == 'A'].n1.mean(); fb = 0.05 / Z[Z.era == 'A'].n2.mean(); ok = {}
for era, g in Z.groupby('era'):
    g = g.reset_index(drop=True)
    print(f"era {era}: T-ADD mean {g.a1.mean():+.3f}R (units {g.n1.mean():.2f}) | T-ADD2 mean {g.a2.mean():+.3f}R (units {g.n2.mean():.2f}), best {g.a2.max():+.1f}R")
    for hc in (0.0, 0.06):
        a = mc(g, 'a1', 'n1', fa, hc); b = mc(g, 'a2', 'n2', fb, hc)
        print(f"  {'backtest' if hc == 0 else 'realistic'}: T-ADD {fa:.1%} median ${a[0]:.0f} / 10% worst ${a[1]:.0f} / 10% best ${a[2]:.0f} / ruin {a[3]:.1%} | "
              f"T-ADD2 {fb:.1%} ${b[0]:.0f} / ${b[1]:.0f} / ${b[2]:.0f} / ruin {b[3]:.1%}")
        if hc == 0: ok[era] = b[0] > a[0] and b[3] <= a[3] + 0.01
print('PASS', bool(all(ok.values())), ok)
