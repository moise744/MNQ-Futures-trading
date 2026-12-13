"""v23.186 per reports/PREREG_TADD_ROBUSTNESS_V23_186.md."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp, E0, END


def tadd(t, k):
    o, h, l, c = t['a']; d = t['dir']; ep = o[E0]
    O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
    R = 0.25 * t['adr'] / 1e4 * ep; e0 = O[E0]; stop = e0 - R; best = e0; u2 = None; pending = False
    for i in range(E0, END + 1):
        if pending: u2 = O[i]; pending = False
        if L[i] <= stop: return min(O[i], stop), u2, R, ep, e0
        best = max(best, C[i]); stop = max(stop, best - R)
        if u2 is None and not pending and C[i] >= e0 + k * R and i < END: pending = True
    return C[END], u2, R, ep, e0


A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    for t in entries(S, era)[0]:
        cost = None; base = net_bp(t, sim(t)) / (0.25 * t['adr'])
        r = dict(era=era, day=t['day'], base=base)
        for k in (0.75, 1.0, 1.5):
            x, u2, R, ep, e0 = tadd(t, k); cost = (0.942 / 1e4 * ep) if era == 'A' else 1.5
            r[f't{k}'] = (x - e0 - cost) / R + (((x - u2 - cost) / R) if u2 is not None else 0.0); r[f'n{k}'] = 1 + (u2 is not None)
        rows.append(r)
Z = pd.DataFrame(rows)


def mc(df, col, f, hc, ncol=None):
    x = df[col].values - hc * (df[ncol].values if ncol else 1)
    months = [x[i] for i in df.groupby(df.day.dt.to_period('M')).indices.values()]
    rng = np.random.default_rng(186); ends = []; dead = 0
    for _ in range(10000):
        e = 200.0; dd = False
        for _m in range(36):
            for r in months[rng.integers(len(months))]:
                e += f * e * r
                if e <= 50: dd = True; break
            if dd: break
        ends.append(e); dead += dd
    return np.median(ends), dead / 10000


rate = {k: Z[Z.era == 'A'][f'n{k}'].mean() for k in (0.75, 1.0, 1.5)}
robust = True
for era, g in Z.groupby('era'):
    g = g.reset_index(drop=True)
    for hc in (0.0, 0.06):
        b = mc(g, 'base', 0.05, hc); line = f"era {era} {'backtest' if hc == 0 else 'realistic'}: ODM1-T 5% ${b[0]:.0f} ruin {b[1]:.1%}"
        for k in (0.75, 1.0, 1.5):
            f = 0.05 / rate[k]; t = mc(g, f't{k}', f, hc, f'n{k}'); line += f" | k{k} ({f:.1%}) ${t[0]:.0f} ruin {t[1]:.1%}"
            if hc == 0 and not (t[0] > b[0] and t[1] <= b[1] + 0.01): robust = False
        print(line)
print('era-A add rates:', {k: f'{v - 1:.0%}' for k, v in rate.items()}, '| ROBUST', robust)
