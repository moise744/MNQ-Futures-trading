"""v23.184 per reports/PREREG_ODM1T_TADD_EQUAL_EXPOSURE_V23_184.md."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
src = open('scripts/odm1t_protected_add.py').read().split('\nA, B = load()')[0]; ns = {}; exec(compile(src, 'tadd', 'exec'), ns)
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp, E0
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    for t in entries(S, era)[0]:
        x, u2, R, ep = ns['tadd'](t); d = t['dir']; e0 = t['a'][0][E0] * (1 if d > 0 else -1)
        cost = (0.942 / 1e4 * ep) if era == 'A' else 1.5
        r1 = (x - e0 - cost) / R; r2 = ((x - u2 - cost) / R) if u2 is not None else 0.0
        rows.append(dict(era=era, day=t['day'], base=net_bp(t, sim(t)) / (0.25 * t['adr']), tadd=r1 + r2, nu=1 + (u2 is not None)))
Z = pd.DataFrame(rows)


def mc(df, col, f, hc):
    x = df[col].values - hc * (df.nu.values if col == 'tadd' else 1)
    months = [x[idx] for idx in df.groupby(df.day.dt.to_period('M')).indices.values()]
    rng = np.random.default_rng(184); ends = []; dead = 0
    for _ in range(10000):
        e = 200.0; dd = False
        for _m in range(36):
            for r in months[rng.integers(len(months))]:
                e += f * e * r
                if e <= 50: dd = True; break
            if dd: break
        ends.append(e); dead += dd
    return np.median(ends), np.percentile(ends, 10), np.percentile(ends, 90), dead / 10000


ok = {}
for era, g in Z.groupby('era'):
    g = g.reset_index(drop=True)
    for hc in (0.0, 0.06):
        b = mc(g, 'base', 0.05, hc); t = mc(g, 'tadd', 0.035, hc)
        print(f"era {era} {'backtest' if hc == 0 else 'realistic'}: ODM1-T 5% median ${b[0]:.0f} / 10% worst ${b[1]:.0f} / 10% best ${b[2]:.0f} / ruin {b[3]:.1%} | "
              f"T-ADD 3.5% median ${t[0]:.0f} / ${t[1]:.0f} / ${t[2]:.0f} / ruin {t[3]:.1%}")
        if hc == 0: ok[era] = t[0] > b[0] and t[3] <= b[3] + 0.01
print(f"add rate era A {Z[Z.era == 'A'].nu.mean() - 1:.0%}, era B {Z[Z.era == 'B'].nu.mean() - 1:.0%} | PASS (both eras) {bool(all(ok.values()))} {ok}")
