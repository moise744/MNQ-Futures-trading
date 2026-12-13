"""Funded-stage bootstrap + break-even edge for GAU50/TCP50 (CAA1 trade shape, edge shifted per trade). Same rules/assumptions as earn2trade_prop_sim.py."""
import numpy as np, pandas as pd
exec(open('scripts/earn2trade_prop_sim.py').read().split('res = {}')[0])
rng = np.random.default_rng(3)
WK = pd.Series(CAL).dt.to_period('W'); weeks = [list(np.where(WK == w)[0]) for w in WK.unique()]
tgt, ddl, dll, fee = ACCTS['GAU50 / TCP50']
def run(vals, n=3000):
    passes = fees = 0; pays = []
    for _ in range(n):
        bal = hw = best = 0.0; d = 0; st = 'open'
        while d < 750 and st == 'open':
            for i in weeks[rng.integers(len(weeks))]:
                d += 1; pnl, worst = vals[i]
                if worst <= -dll or bal + worst <= hw - ddl: st = 'fail'; break
                bal += pnl; hw = max(hw, bal); best = max(best, pnl)
                if bal >= tgt and best < 0.3 * bal: st = 'pass'; break
        fees += int(np.ceil(d / 21)) * fee
        if st == 'pass':
            passes += 1; bal = hw = paid = 0.0; act = 139.0; d = 0; alive = True
            while d < 250 and alive:                                              # funded year
                for j, i in enumerate(weeks[rng.integers(len(weeks))]):
                    d += 1; pnl, worst = vals[i]
                    if worst <= -dll or bal + worst <= min(0.0, hw - ddl): alive = False; break
                    bal += pnl; hw = max(hw, bal)
                if alive and bal > ddl:
                    x = bal - ddl; bal -= x; take = 0.8 * x; f = min(act, take); take -= f; act -= f; paid += take
            pays.append(paid)
    p = passes / n
    return dict(p_pass=round(p * 100, 1), fee_per_pass=round(fees / passes) if passes else None, payout_per_pass_1y=round(np.mean(pays)) if pays else 0,
                ev_per_pass=round(np.mean(pays) - fees / passes) if passes else None, ev_per_month_spent=round((sum(pays) - fees) / (fees / fee)))
rows = []
for shift in (0.0, -2.14, 2.0, 4.0, 6.0, 10.0):
    base = CAA1.assign(net=CAA1.net + shift)
    for m in (2, 3, 4, 5, 6, 8):
        dmp = daily([base], m); vals = [dmp.get(c, (0.0, 0.0)) for c in CAL]
        rows.append(dict(edge_pts=round(CAA1.net.mean() + shift, 2), micros=m, **run(vals)))
df = pd.DataFrame(rows); df.to_csv('reports/earn2trade_breakeven.csv', index=False); print(df.to_string(index=False))
