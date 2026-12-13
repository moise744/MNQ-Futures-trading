"""v23.181 per reports/PREREG_ODM1T_NQES1_PAIR_V23_181.md."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
A, B = load(); Z = pd.read_csv('reports/small_stop_be_trail_v23_171.csv', parse_dates=['day'])
N = Z[(Z.strat == 'NQES1') & (Z['var'] == 'BASE_nostop')].copy(); N['D'] = 4 * N.Rn
SCH = {'P0': (0.05, 0.0), 'P1': (0.025, 0.025), 'P2': (0.04, 0.02), 'P3': (0.05, 0.025)}
res = {}
for era, S, st in (('A', A, 'sel'), ('B', B, 'val')):
    O = pd.DataFrame([dict(day=t['day'], o=net_bp(t, sim(t)) / (0.25 * t['adr']), ob=0.25 * t['adr']) for t in entries(S, era)[0]]).set_index('day')
    Q = N[N.set == st].set_index('day')
    days = sorted(set(O.index) | set(Q.index))
    J = pd.DataFrame(index=pd.DatetimeIndex(days)); J['o'] = O.o; J['q'] = Q.net / Q.D; J['or'] = O.o - 0.06; J['qr'] = (Q.net - 1.0) / Q.D; J = J.fillna(0.0)
    print(f"era {era}: days with a signal {len(J)}, both legs same day {int(((J.o != 0) & (J.q != 0)).sum())}, corr {J[['o', 'q']].corr().iloc[0, 1]:+.2f}")
    for real in (False, True):
        cols = ['or', 'qr'] if real else ['o', 'q']
        months = [g[cols].values for _, g in J.groupby(J.index.to_period('M'))]
        for sc, (fo, fq) in SCH.items():
            rng = np.random.default_rng(181); ends = []; dead = 0
            for _ in range(10000):
                e = 200.0; d_ = False
                for _m in range(36):
                    for x in months[rng.integers(len(months))]:
                        e *= max(1 + fo * x[0] + fq * x[1], 0.0)
                        if e <= 50: d_ = True; break
                    if d_: break
                ends.append(e); dead += d_
            ends = np.array(ends); res[(era, real, sc)] = (np.median(ends), np.percentile(ends, 10), np.percentile(ends, 90), (ends < 200).mean(), dead / 10000)
for era in ('A', 'B'):
    for real in (False, True):
        print(f"\nera {era}, {'realistic' if real else 'backtest'} edge, 36 months from $200: scheme | median | 10% worst | 10% best | P(end<$200) | P(<=$50)")
        for sc in SCH:
            m, lo, hi, pl, pr = res[(era, real, sc)]; print(f"  {sc} | ${m:6.0f} | ${lo:5.0f} | ${hi:6.0f} | {pl:4.0%} | {pr:5.1%}")
ok = [s for s in SCH if res[('A', False, s)][4] <= 0.05]; pick = max(ok, key=lambda s: res[('A', False, s)][0])
b, p0 = res[('B', False, pick)], res[('B', False, 'P0')]
print(f"\nSELECTED on era A: {pick} | era B median ${b[0]:.0f} vs P0 ${p0[0]:.0f}, ruin {b[4]:.1%} vs {p0[4]:.1%} -> PASS {bool(b[0] > p0[0] and b[4] <= p0[4] + 0.01)}")
