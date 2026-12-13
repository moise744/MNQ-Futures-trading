"""v23.200 per reports/PREREG_ODM1_SNIPER_PULLBACK_V23_200.md: pullback (sniper) entries with a structural stop on ODM1 signal days."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp, E0, END
TICK = 0.25


def sniper(t, k, era):
    o, h, l, c = t['a']; d = t['dir']
    O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)              # mirrored: always a long
    M = C[4] - O[0]; lim = C[4] - k * M; stop = O[0] - TICK
    for i in range(E0, 60):                                                # 09:35-10:29
        if L[i] <= lim - TICK:
            fill = min(O[i], lim); r = fill - stop
            if r <= 0: return None
            cost = (0.942 / 1e4 * abs(fill)) if era == 'A' else 1.5
            if L[i] <= stop: return (stop - fill - cost) / r                # stopped in the fill minute (conservative)
            best = C[i]; stp = max(stop, best - r)
            for j in range(i + 1, END + 1):
                if L[j] <= stp: return (min(O[j], stp) - fill - cost) / r
                best = max(best, C[j]); stp = max(stp, best - r)
            return (C[END] - fill - cost) / r
    return None


def boundary():                                                              # hand-built long day: open 100, 09:34 close 110, pull back to 105, then trend
    n = 390; c = np.full(n, 120.0); c[:5] = [102, 104, 106, 108, 110]; c[5:8] = [107, 105.5, 108]; c[8:] = np.linspace(110, 140, n - 8)
    o = np.r_[100.0, c[:-1]]; h = np.maximum(o, c) + 0.1; l = np.minimum(o, c) - 0.1; l[6] = 104.5
    t = dict(a=(o, h, l, c), dir=1.0)
    res = sniper(t, 0.5, 'B'); fill = 105.0; r = fill - (100 - TICK)
    exp = (c[END] - fill - 1.5) / r
    assert abs(res - exp) < 1e-9, (res, exp); print(f'boundary: hand-built day gives {res:.4f} R_s = expected {exp:.4f}')


boundary()
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    for t in entries(S, era)[0]:
        r = dict(era=era, day=t['day'], odm1t=net_bp(t, sim(t)) / (0.25 * t['adr']))
        for k, nm in ((0.382, 'S38'), (0.5, 'S50'), (0.618, 'S62')):
            v = sniper(t, k, era); r[nm] = np.nan if v is None else v
        rows.append(r)
Z = pd.DataFrame(rows); V = ['S38', 'S50', 'S62']
print('boundary: ODM1-T mean R', Z.groupby('era').odm1t.mean().round(4).to_dict())
for era, g in Z.groupby('era'):
    print(f"\n=== era {era}: {len(g)} signal days | ODM1-T mean R per day {g.odm1t.mean():+.3f}, 3R+ {(g.odm1t >= 3).mean():.1%}, 5R+ {(g.odm1t >= 5).mean():.1%}, best {g.odm1t.max():+.1f}R ===")
    for v in V:
        x = g[v]; f = x.notna(); xf = x[f]; per_day = x.fillna(0).mean()
        print(f"  {v}: fill {f.mean():.0%} | per signal day {per_day:+.3f} R_s | per fill {xf.mean():+.3f}, win {(xf > 0).mean():.0%}, avg win {xf[xf > 0].mean():+.2f} / loss {xf[xf <= 0].mean():+.2f} | "
              f"3R+ {(x >= 3).mean():.1%}, 5R+ {(x >= 5).mean():.1%} of days, best {xf.max():+.1f} | missed days' ODM1-T {g.odm1t[~f].mean():+.3f}R vs filled days {g.odm1t[f].mean():+.3f}R")
sel = max(V, key=lambda v: Z[Z.era == 'A'][v].fillna(0).mean()); ga = Z[Z.era == 'A']
c1a = ga[sel].fillna(0).mean() > ga.odm1t.mean()


def sample(g, n=10000):
    idx = list(g.groupby(g.day.dt.to_period('M')).indices.values()); rng = np.random.default_rng(200)
    paths = [np.concatenate([idx[rng.integers(len(idx))] for _ in range(36)]) for _ in range(n)]
    L = max(len(x) for x in paths); I = np.zeros((n, L), int); M = np.zeros((n, L), bool)
    for k, x in enumerate(paths): I[k, :len(x)] = x; M[k, :len(x)] = True
    return I, M


def run(x, filled, f, hc, I, M, start=500.0):
    r = (x - hc * filled)[I]; e = np.full(I.shape[0], start); dead = np.zeros(I.shape[0], bool)
    for j in range(I.shape[1]):
        live = M[:, j] & ~dead; e = np.where(live, e + f * e * r[:, j], e); dead |= live & (e <= 0.25 * start)
    return np.median(e), np.percentile(e, 10), np.percentile(e, 90), dead.mean()


out = {}
for era, g in Z.groupby('era'):
    g = g.sort_values('day').reset_index(drop=True); I, M = sample(g)
    for nm, x, fl in (('ODM1-T', g.odm1t.values, np.ones(len(g))), (sel, g[sel].fillna(0).values, g[sel].notna().values.astype(float))):
        a = run(x, fl, 0.04, 0, I, M); b = run(x, fl, 0.04, 0.06, I, M); out[(era, nm)] = (a, b)
        e = 500.0
        for v in x: e += 0.04 * e * v
        print(f"era {era} {nm:6s} at 4% from $500: median ${a[0]:,.0f} / 10% worst ${a[1]:,.0f} / 10% best ${a[2]:,.0f} / ruin {a[3]:.1%} | realistic ${b[0]:,.0f} / ruin {b[3]:.1%} | actual order ${e:,.0f}")
gb = Z[Z.era == 'B']; c1b = gb[sel].fillna(0).mean() > gb.odm1t.mean()
c2 = out[('B', sel)][0][0] > out[('B', 'ODM1-T')][0][0] and out[('B', sel)][1][3] <= out[('B', 'ODM1-T')][1][3] + 0.01
print(f"\nselected on era A: {sel} (beats ODM1-T per day in A: {c1a}) | era B per day {c1b}, money {c2} -> {'PASS' if c1a and c1b and c2 else 'FAIL'}")
