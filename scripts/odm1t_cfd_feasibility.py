"""v23.179 per reports/PREREG_ODM1T_CFD_FEASIBILITY_V23_179.md."""
import json
import numpy as np, pandas as pd
D = pd.DataFrame([d for d in json.load(open('reports/odm1t_calendar.json')) if 'R' in d]); D['date'] = pd.to_datetime(D.date)
print(f"trades {len(D)} | R points median {D.r.median():.0f} (range {D.r.min():.0f}-{D.r.max():.0f})")
M = [list(zip(g.R.values, g.r.values)) for _, g in D.groupby(D.date.dt.to_period('M'))]


def step(eq, R, Rpts, q, c):
    if q == 0: pp = 0.05 * eq / Rpts
    else: pp = np.floor(0.05 * eq / Rpts / q + 1e-9) * q
    if pp <= 0: return eq, True, 0.0
    return eq + pp * (R * Rpts - c), False, pp * Rpts / eq


rows = []
for q in (0.0, 0.01, 0.05, 0.10, 1.0):
    for c in (0, 1, 2, 4):
        eq = 200.0; sk = 0; rk = []
        for R, Rp in zip(D.R, D.r):
            eq, s, f = step(eq, R, Rp, q, c); sk += s; rk.append(f) if not s else None
        rng = np.random.default_rng(179); ends = []; dead = 0
        for _ in range(5000):
            e = 200.0; d_ = False
            for _m in range(36):
                for R, Rp in M[rng.integers(len(M))]:
                    e, _, _ = step(e, R, Rp, q, c)
                    if e <= 50: d_ = True; break
                if d_: break
            ends.append(e); dead += d_
        rows.append(dict(step=q, extra_cost_pts=c, actual_final=round(eq), skipped=f"{sk / len(D):.0%}", avg_risk=f"{np.mean(rk):.1%}" if rk else '-',
                         median_36m=round(np.median(ends)), p_ruin=f"{dead / 5000:.1%}"))
T = pd.DataFrame(rows); print(T.to_string(index=False))
ref = T[(T.step == 0.0) & (T.extra_cost_pts == 0)].median_36m.iloc[0]; cell = T[(T.step == 0.10) & (T.extra_cost_pts == 2)].iloc[0]
print(f"\nPASS (feasible): q=$0.10/pt, extra 2 pts keeps {cell.median_36m / ref:.0%} of the ideal median, ruin {cell.p_ruin} -> {bool(cell.median_36m >= 0.8 * ref and float(cell.p_ruin[:-1]) <= 5)}")
