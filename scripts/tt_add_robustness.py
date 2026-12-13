"""v23.192 per reports/PREREG_TT_ADD_ROBUSTNESS_V23_192.md."""
import sys, json
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
ns = {}; exec(compile(open('scripts/tadd_time_confirmed.py').read().split('\n# boundary')[0], 'tt', 'exec'), ns)
tadd_time, units, TADD = ns['tadd_time'], ns['units'], ns['TADD']
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp, E0
from odm1t_daily import sessions_from_csv


def rows_for(T, era):
    out = []
    for t in T:
        a1, a2 = units(t, TADD, era); r = dict(day=t['day'], base=net_bp(t, sim(t)) / (0.25 * t['adr']), tadd=a1 + (a2 or 0), nu_tadd=1 + (a2 is not None))
        for m in (15, 30, 45, 60):
            b1, b2 = units(t, lambda q: tadd_time(q, E0 + m), era); r[f'tt{m}'] = b1 + (b2 or 0); r[f'nu{m}'] = 1 + (b2 is not None)
        out.append(r)
    return pd.DataFrame(out).sort_values('day').reset_index(drop=True)


def mc(df, col, nu, f):
    x = df[col].values if nu is None else df[col].values
    months = [x[idx] for idx in df.groupby(df.day.dt.to_period('M')).indices.values()]
    rng = np.random.default_rng(192); ends = []; dead = 0
    for _ in range(10000):
        e = 200.0; dd = False
        for _m in range(36):
            for r in months[rng.integers(len(months))]:
                e += f * e * r
                if e <= 50: dd = True; break
            if dd: break
        ends.append(e); dead += dd
    return np.median(ends), dead / 10000


def path(df, col, f):
    e = 200.0; eq = []
    for r in df[col]: e += f * e * r; eq.append(e)
    eq = np.array(eq); dd = (eq / np.maximum.accumulate(np.r_[200.0, eq])[1:] - 1).min()
    s = m = 0
    for v in df[col]: s = s + 1 if v <= 0 else 0; m = max(m, s)
    return eq, dd, m


A, B = load(); Z = {'A': rows_for(entries(A, 'A')[0], 'A'), 'B': rows_for(entries(B, 'B')[0], 'B')}
F = {m: round(0.05 / (1 + (Z['A'][f'nu{m}'] - 1).mean()), 3) for m in (15, 30, 45, 60)}
print('equal-exposure base by gate:', {m: f'{v:.1%}' for m, v in F.items()})
robust = True
for era in 'AB':
    g = Z[era]; t = mc(g, 'tadd', None, 0.035); line = f"era {era}: T-ADD 3.5% ${t[0]:.0f} ruin {t[1]:.1%}"
    for m in (15, 30, 45, 60):
        q = mc(g, f'tt{m}', None, F[m]); line += f" | {m}m {F[m]:.1%} ${q[0]:.0f} ruin {q[1]:.1%}"
        if m != 30 and not (q[0] >= t[0] and q[1] <= t[1] + 0.01): robust = False
    print(line)
print('ROBUST' if robust else 'FRAGILE')

S = sessions_from_csv('data/forward_bars/combined.csv'); T26 = [t for t in entries(S, 'B')[0] if t['day'].year == 2026]
Z26 = rows_for(T26, 'B'); print(f"\n2026 Jan-May: {len(Z26)} trades, TT-ADD adds on {(Z26.nu30 > 1).mean():.0%}")
for col, f, lab in (('base', 0.05, 'ODM1-T 5%'), ('tadd', 0.035, 'T-ADD 3.5%'), ('tt30', F[30], f'TT-ADD {F[30]:.1%}')):
    eq, dd, st = path(Z26, col, f); print(f"  {lab:12s}: mean {Z26[col].mean():+.3f}R, $200 -> ${eq[-1]:.0f} (lowest ${eq.min():.0f}), worst drop {dd:.0%}, losing streak {st}")

curves = {}
for era, g in (('A', Z['A']), ('B', pd.concat([Z['B'], Z26]).sort_values('day').reset_index(drop=True))):
    print(f"\nera {era} actual order from $200:")
    cols = (('base', 0.05, 'ODM1-T 5%'), ('tadd', 0.035, 'T-ADD 3.5%'), ('tt30', F[30], f'TT-ADD {F[30]:.1%}'))
    P = {}
    for col, f, lab in cols:
        eq, dd, st = path(g, col, f); P[col] = eq
        s_eq = pd.Series(eq, index=pd.DatetimeIndex(g.day)); yr = s_eq.groupby(s_eq.index.year).last(); prev = yr.shift(1).fillna(200.0)
        print(f"  {lab:12s}: final ${eq[-1]:,.0f}, worst drop {dd:.0%}, longest losing streak {st} | years " + ' '.join(f"{y}:{v:+.0%}" for y, v in (yr / prev - 1).items()))
    curves[era] = [[str(d.date()), round(P['base'][i], 2), round(P['tadd'][i], 2), round(P['tt30'][i], 2)] for i, d in enumerate(g.day)]
json.dump(curves, open('reports/tt_add_curves.json', 'w'))
