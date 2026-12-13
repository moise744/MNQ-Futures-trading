"""v23.191 per reports/PREREG_TADD_TIME_CONFIRMED_V23_191.md: add at +1R only once the trade is >= 30 minutes old."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
src = open('scripts/odm1t_protected_add.py').read().split('\nA, B = load()')[0]; ns = {}; exec(compile(src, 'tadd', 'exec'), ns)
from two_era_rule_library import load
from odm1t_levers import entries, E0, END
TADD = ns['tadd']


def tadd_time(t, min_i=E0 + 30):
    o, h, l, c = t['a']; d = t['dir']; ep = o[E0]
    O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
    R = 0.25 * t['adr'] / 1e4 * ep; e0 = O[E0]; stop = e0 - R; best = e0; u2 = None; pending = False
    for i in range(E0, END + 1):
        if pending: u2 = O[i]; pending = False
        if L[i] <= stop:
            return min(O[i], stop), u2, R, ep
        best = max(best, C[i]); stop = max(stop, best - R)
        if u2 is None and not pending and i >= min_i and C[i] >= e0 + R and i < END: pending = True
    return C[END], u2, R, ep


def units(t, fn, era):
    x, u2, R, ep = fn(t); e0 = t['a'][0][E0] * (1 if t['dir'] > 0 else -1)
    cost = (0.942 / 1e4 * ep) if era == 'A' else 1.5
    r1 = (x - e0 - cost) / R; r2 = ((x - u2 - cost) / R) if u2 is not None else None
    return r1, r2


# boundary: with min_i = E0 the time rule must reproduce T-ADD exactly
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    for t in entries(S, era)[0]:
        a1, a2 = units(t, TADD, era); b1, b2 = units(t, tadd_time, era)
        z1, z2 = units(t, lambda q: tadd_time(q, E0), era)
        assert abs(z1 - a1) < 1e-9 and ((z2 is None) == (a2 is None)) and (z2 is None or abs(z2 - a2) < 1e-9)
        rows.append(dict(era=era, day=t['day'], tadd=a1 + (a2 or 0), tt=b1 + (b2 or 0), nu_tadd=1 + (a2 is not None), nu_tt=1 + (b2 is not None),
                         add_tadd=a2 is not None, add_tt=b2 is not None))
Z = pd.DataFrame(rows); print('boundary: min_i = E0 reproduces T-ADD exactly')
rate_a = Z[Z.era == 'A'].add_tt.mean(); f_tt = round(0.05 / (1 + rate_a), 3)
print(f"TT-ADD add rate era A {rate_a:.0%} (T-ADD {Z[Z.era == 'A'].add_tadd.mean():.0%}), era B {Z[Z.era == 'B'].add_tt.mean():.0%} -> base risk {f_tt:.1%}")


def mc(df, col, nu, f, hc):
    x = df[col].values - hc * df[nu].values
    months = [x[idx] for idx in df.groupby(df.day.dt.to_period('M')).indices.values()]
    rng = np.random.default_rng(191); ends = []; dead = 0
    for _ in range(10000):
        e = 200.0; dd = False
        for _m in range(36):
            for r in months[rng.integers(len(months))]:
                e += f * e * r
                if e <= 50: dd = True; break
            if dd: break
        ends.append(e); dead += dd
    return np.median(ends), np.percentile(ends, 10), np.percentile(ends, 90), dead / 10000


def streak(x):
    s = m = 0
    for v in x: s = s + 1 if v <= 0 else 0; m = max(m, s)
    return m


ok = {}
for era, g in Z.groupby('era'):
    g = g.sort_values('day').reset_index(drop=True)
    for col, add in (('tadd', 'add_tadd'), ('tt', 'add_tt')):
        a = g[g[add]]
        print(f"era {era} {col:4s}: mean {g[col].mean():+.3f}R, Sharpe {g[col].mean() / g[col].std():.3f}, best {g[col].max():+.1f}R, "
              f"longest losing streak {streak(g[col])}, add-days ending <= 0: {(a[col] <= 0).mean():.0%} of {len(a)}")
    for hc in (0.0, 0.06):
        t = mc(g, 'tadd', 'nu_tadd', 0.035, hc); q = mc(g, 'tt', 'nu_tt', f_tt, hc)
        print(f"  {'backtest ' if hc == 0 else 'realistic'}: T-ADD 3.5% ${t[0]:.0f} / ${t[1]:.0f} / ${t[2]:.0f} / ruin {t[3]:.1%} | "
              f"TT-ADD {f_tt:.1%} ${q[0]:.0f} / ${q[1]:.0f} / ${q[2]:.0f} / ruin {q[3]:.1%}")
        if hc == 0: ok[era] = q[0] >= t[0] and q[3] <= t[3] + 0.01
print(f"era A selection {ok['A']} | era B validation {ok['B']} -> PASS {ok['A'] and ok['B']}")
