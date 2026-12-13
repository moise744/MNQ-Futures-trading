"""v24.6: Databento-only versions of the ODM1-T Results dashboard files (owner rule v24.5).

summary / yearly / equity / monthly / montecarlo: the 2012-19 CFD rows are dropped (the MNQ rows never depended on them).
breakdown / rdist / exits pooled 2012-19 with 2020-25, so they are recomputed on Databento MNQ 2020-2025 only, with the
same frozen engine and the same formulas as scripts/odm1t_full_stats.py. Output: reports/odm1t_site_databento/*.csv."""
import os, pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from two_era_rule_library import to_sessions
from odm1t_full_stats import entries, sim, E0

SRC, OUT = 'reports/odm1t_site', 'reports/odm1t_site_databento'; os.makedirs(OUT, exist_ok=True)
s = pd.read_csv(f'{SRC}/summary.csv'); s[~s.period.str.contains('2012')].to_csv(f'{OUT}/summary.csv', index=False)
y = pd.read_csv(f'{SRC}/yearly.csv'); y[y.year >= 2020].to_csv(f'{OUT}/yearly.csv', index=False)
e = pd.read_csv(f'{SRC}/equity.csv'); e[~e.series.str.contains('2012')].to_csv(f'{OUT}/equity.csv', index=False)
for f in ('monthly.csv', 'montecarlo.csv'): pd.read_csv(f'{SRC}/{f}').to_csv(f'{OUT}/{f}', index=False)

D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))          # Databento corpus cache (build_rth_cache.py)
B = to_sessions(pd.concat([g for k, g in D.items() if 2020 <= k.year <= 2025]).sort_index(), ['open', 'high', 'low', 'close'])
rows = []
for t in entries(B, 'B'):
    ep = t['a'][0][E0]; Rpt = 0.25 * t['adr'] / 1e4 * ep
    for name, k in (('ODM1', None), ('ODM1-T 1R', 1.0), ('ODM1-T 1.5R', 1.5)):
        g, ix, why, mfe, mae = sim(t, k); net_pt = g - 1.5; rk = Rpt * (k or 1)
        rows.append(dict(day=t['day'], v=name, side='Long' if t['dir'] > 0 else 'Short', net_bp=net_pt / ep * 1e4, mins=ix - E0 + 1, why=why,
                         mfe_R=mfe / rk, mae_R=mae / rk, Rmult=net_pt / rk))
G = pd.DataFrame(rows)
chk = G[G.v == 'ODM1-T 1R'].net_bp.mean(); print(f'boundary: ODM1-T 1R Databento 2020-25 {chk:+.2f} bp (expect +4.59), trades {int((G.v == "ODM1").sum())} (expect 444)')
bd, rd, ex = [], [], []
for v, g in G.groupby('v', sort=False):
    for sd, h in g.groupby('side'): bd.append(dict(variant=v, group='Direction', key=sd, trades=len(h), mean_bp=round(h.net_bp.mean(), 2)))
    for w in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']:
        h = g[g.day.dt.day_name() == w]; bd.append(dict(variant=v, group='Weekday', key=w, trades=len(h), mean_bp=round(h.net_bp.mean(), 2)))
    hist, edges = np.histogram(np.clip(g.Rmult, -3, 5.99), bins=np.arange(-3, 6.5, 0.5))
    rd += [dict(variant=v, r_from=float(a), trades=int(n)) for a, n in zip(edges[:-1], hist)]
    ex.append(dict(variant=v, stop_share=round(float((g.why == 'stop').mean()), 3), mins_median=float(g.mins.median()), mins_p25=float(g.mins.quantile(.25)),
                   mins_p75=float(g.mins.quantile(.75)), mfe_R_median=round(float(g.mfe_R.median()), 2), mae_R_median=round(float(g.mae_R.median()), 2)))
order = {'ODM1': 0, 'ODM1-T 1R': 1, 'ODM1-T 1.5R': 2}
pd.DataFrame(bd).sort_values(['group', 'variant'], key=lambda c: c.map(order) if c.name == 'variant' else c, kind='stable').to_csv(f'{OUT}/breakdown.csv', index=False)
pd.DataFrame(rd).to_csv(f'{OUT}/rdist.csv', index=False); pd.DataFrame(ex).to_csv(f'{OUT}/exits.csv', index=False)
print(pd.DataFrame(ex).to_string(index=False)); print('written', OUT)
