"""v23.183 per reports/PREREG_ODM1T_PROTECTED_ADD_V23_183.md."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp, E0, END


def tadd(t):
    o, h, l, c = t['a']; d = t['dir']; ep = o[E0]
    O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
    R = 0.25 * t['adr'] / 1e4 * ep; e0 = O[E0]; stop = e0 - R; best = e0; u2 = None; pending = False
    for i in range(E0, END + 1):
        if pending: u2 = O[i]; pending = False
        if L[i] <= stop:
            x = min(O[i], stop); return x, u2, R, ep
        best = max(best, C[i]); stop = max(stop, best - R)
        if u2 is None and not pending and C[i] >= e0 + R and i < END: pending = True
    return C[END], u2, R, ep


A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    for t in entries(S, era)[0]:
        x, u2, R, ep = tadd(t); d = t['dir']; o = t['a'][0]; e0 = o[E0] * (1 if d > 0 else -1)
        cost = (0.942 / 1e4 * ep) if era == 'A' else 1.5
        base = net_bp(t, sim(t)) / (0.25 * t['adr'])
        r1 = (x - e0 - cost) / R; r2 = ((x - u2 - cost) / R) if u2 is not None else 0.0
        rows.append(dict(era=era, day=t['day'], base=base, tadd=r1 + r2, unit1=r1, added=u2 is not None, nunits=1 + (u2 is not None)))
Z = pd.DataFrame(rows)
for era, g in Z.groupby('era'):
    print(f"era {era}: boundary unit1 vs ODM1-T mean {g.unit1.mean():+.4f} vs {g.base.mean():+.4f} R | added on {g.added.mean():.0%} of trades")


def mc(x, n_months=36, hc=0.0, units=None):
    df = pd.DataFrame({'x': x.values - (hc * (units.values if units is not None else 1)), 'm': x.index.to_period('M')})
    months = [g.x.values for _, g in df.groupby('m')]; rng = np.random.default_rng(183); ends = []; dead = 0
    for _ in range(10000):
        e = 200.0; dd = False
        for _m in range(n_months):
            for r in months[rng.integers(len(months))]:
                e += 0.05 * e * r
                if e <= 50: dd = True; break
            if dd: break
        ends.append(e); dead += dd
    return np.median(ends), np.percentile(ends, 10), np.percentile(ends, 90), dead / 10000


out = {}
for era, g in Z.groupby('era'):
    g = g.set_index('day')
    for col in ('base', 'tadd'):
        sh = g[col].mean() / g[col].std(); m = mc(g[col]); mr = mc(g[col], hc=0.06, units=g.nunits if col == 'tadd' else None)
        out[(era, col)] = (sh, *m)
        print(f"era {era} {col:4s}: mean {g[col].mean():+.3f}R, Sharpe {sh:.3f}, win {(g[col] > 0).mean():.0%}, worst {g[col].min():+.2f}R, best {g[col].max():+.1f}R | "
              f"$200 36m: median ${m[0]:.0f}, 10% worst ${m[1]:.0f}, 10% best ${m[2]:.0f}, ruin {m[3]:.1%} | realistic median ${mr[0]:.0f}, ruin {mr[3]:.1%}")
a = out[('A', 'tadd')][0] > out[('A', 'base')][0] and out[('A', 'tadd')][1] > out[('A', 'base')][1]
b = out[('B', 'tadd')][0] > out[('B', 'base')][0] and out[('B', 'tadd')][1] > out[('B', 'base')][1] and out[('B', 'tadd')][4] <= out[('B', 'base')][4] + 0.01
print(f"era A better: {a} | era B better: {b} -> PASS {bool(a and b)}")
