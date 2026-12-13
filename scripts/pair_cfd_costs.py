"""v23.182 per reports/PREREG_PAIR_CFD_COSTS_V23_182.md."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
A, B = load(); Z = pd.read_csv('reports/small_stop_be_trail_v23_171.csv', parse_dates=['day'])
N = Z[(Z.strat == 'NQES1') & (Z['var'] == 'BASE_nostop') & (Z.set == 'val')].copy(); N['D'] = 4 * N.Rn
O = pd.DataFrame([dict(day=t['day'], o=net_bp(t, sim(t)) / (0.25 * t['adr']), Rpts=0.25 * t['adr'] / 1e4 * t['a'][0][5]) for t in entries(B, 'B')[0]]).set_index('day')
Q = N.set_index('day'); days = sorted(set(O.index) | set(Q.index))
J = pd.DataFrame(index=pd.DatetimeIndex(days)); J['o'] = O.o; J['Rp'] = O.Rpts; J['qn'] = Q.net; J['D'] = Q.D
print(f"ODM1-T R median {J.Rp.median():.0f} pts | NQES1 D median {J.D.median():.1f} bp")


def mc(co, cq, fo, fq):
    o = (J.o - co / J.Rp).fillna(0.0); q = ((J.qn - cq) / J.D).fillna(0.0)
    X = pd.DataFrame({'o': o, 'q': q}); months = [g.values for _, g in X.groupby(X.index.to_period('M'))]
    rng = np.random.default_rng(182); ends = []; dead = 0
    for _ in range(10000):
        e = 200.0; d_ = False
        for _m in range(36):
            for x in months[rng.integers(len(months))]:
                e *= max(1 + fo * x[0] + fq * x[1], 0.0)
                if e <= 50: d_ = True; break
            if d_: break
        ends.append(e); dead += d_
    return np.median(ends), dead / 10000


rows = []
for co in (0, 1, 2, 3):
    m0, r0 = mc(co, 0, 0.05, 0.0)
    for cq in (0, 2, 4, 6):
        m2, r2 = mc(co, cq, 0.04, 0.02); rows.append(dict(odm_extra_pts=co, nqes_extra_bp=cq, P0_median=round(m0), P0_ruin=f"{r0:.1%}", P2_median=round(m2), P2_ruin=f"{r2:.1%}", P2_beats=m2 > m0))
T = pd.DataFrame(rows); print(T.to_string(index=False))
for co in (0, 1, 2, 3):
    s = T[(T.odm_extra_pts == co) & T.P2_beats]; print(f"ODM1-T extra {co} pt: NQES1 still adds value up to {s.nqes_extra_bp.max() if len(s) else 'none'} bp extra per pair trade")
