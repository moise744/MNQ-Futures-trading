"""Bootstrap version of earn2trade_prop_sim.py: evaluation paths built from randomly drawn real weeks (2020-2025), 4,000 per cell."""
import numpy as np, pandas as pd
src = open('scripts/earn2trade_prop_sim.py').read().split('res = {}')[0]; exec(src)
rng = np.random.default_rng(7)
WK = pd.Series(CAL).dt.to_period('W'); weeks = [list(np.where(WK == w)[0]) for w in WK.unique()]
def sim(dmp, tgt, ddl, dll, fee, n=4000, maxdays=750):
    vals = [dmp.get(c, (0.0, 0.0)) for c in CAL]; out = []
    for _ in range(n):
        bal = hw = best = 0.0; d = 0; st = 'open'
        while d < maxdays and st == 'open':
            for i in weeks[rng.integers(len(weeks))]:
                d += 1; pnl, worst = vals[i]
                if worst <= -dll or bal + worst <= hw - ddl: st = 'fail'; break
                bal += pnl; hw = max(hw, bal); best = max(best, pnl)
                if bal >= tgt and best < 0.3 * bal: st = 'pass'; break
        out.append((st, d, int(np.ceil(d / 21)) * fee))
    o = pd.DataFrame(out, columns=['st', 'days', 'fees']); p = (o.st == 'pass').mean()
    return dict(p_pass=round(p * 100, 1), p_fail=round((o.st == 'fail').mean() * 100, 1), p_open_3y=round((o.st == 'open').mean() * 100, 1),
                med_days_pass=float(o[o.st == 'pass'].days.median()) if p else None, fee_per_pass=round(o.fees.mean() / p) if p else None)
rows = []
for sname in ('CAA1 (backtest edge)', 'CAA1 (realistic edge)', 'CAA1 realistic + D2N'):
    for aname in ('TCP25', 'GAU50 / TCP50', 'TCP100'):
        tgt, ddl, dll, fee = ACCTS[aname]
        for m in (1, 2, 3, 4, 5, 6, 8, 10):
            rows.append(dict(strategy=sname, account=aname, micros=m, **sim(daily(STRATS[sname], m), tgt, ddl, dll, fee)))
df = pd.DataFrame(rows); df.to_csv('reports/earn2trade_bootstrap_results.csv', index=False); print(df.to_string(index=False))
