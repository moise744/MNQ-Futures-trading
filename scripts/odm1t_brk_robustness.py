"""v23.154 per reports/PREREG_ODM1T_BRK_ROBUSTNESS_V23_154.md."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp, E0
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    T, days = entries(S, era); pos = {d: i for i, d in enumerate(days)}
    for t in T:
        i = pos[t['day']]
        if i < 2: continue
        p, q = days[i - 1], days[i - 2]
        if (t['day'] - p).days > 4 or (era == 'B' and p.year != t['day'].year): continue
        ph, pl = S[p][1].max(), S[p][2].min(); rg = ph - pl; o, h, l, c = t['a']; d = t['dir']; ep = o[E0]
        def out(x, hi, lo): return (x > hi) if d > 0 else (x < lo)
        r = dict(day=t['day'], era=era, net=net_bp(t, sim(t)), V0=out(ep, ph, pl),
                 V1=out(ep, ph - 0.1 * rg, pl + 0.1 * rg), V2=out(ep, ph + 0.1 * rg, pl - 0.1 * rg), V4=out(c[4], ph, pl), V3=np.nan)
        if (t['day'] - q).days <= 6 and not (era == 'B' and q.year != t['day'].year):
            r['V3'] = out(ep, max(ph, S[q][1].max()), min(pl, S[q][2].min()))
        rows.append(r)
D = pd.DataFrame(rows); D['sub'] = pd.cut(D.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
ok = True
for v in ['V0', 'V1', 'V2', 'V3', 'V4']:
    E = D.dropna(subset=[v]); E = E.assign(o=E[v].astype(bool))
    era_d = {e: round(g[g.o].net.mean() - g[~g.o].net.mean(), 2) for e, g in E.groupby('era')}
    sub_d = {str(s): round(g[g.o].net.mean() - g[~g.o].net.mean(), 2) for s, g in E.groupby('sub', observed=True)}
    n_out = E.groupby('era').o.sum().to_dict()
    print(v, 'OUTSIDE-INSIDE by era', era_d, '| by sub-period', sub_d, '| n OUTSIDE', n_out)
    if v != 'V0': ok &= all(x > 0 for x in era_d.values())
print('ROBUST (all 4 variants > 0 in both eras):', ok)
