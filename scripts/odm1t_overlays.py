"""v23.176 per reports/PREREG_ODM1T_OVERLAYS_V23_176.md."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
A, B = load(); M = {}
for era, S in (('A', A), ('B', B)):
    R = pd.DataFrame([dict(day=t['day'], r=net_bp(t, sim(t)) / (0.25 * t['adr'])) for t in entries(S, era)[0]])
    M[era] = [g.r.values for _, g in R.groupby(R.day.dt.to_period('M'))]


def path(months, rng, ov, hc, n_tr=246):
    eq = 200.0; pk = 200.0; pot = 0.0; base = 200.0; n = 0; dead = False
    while n < n_tr and not dead:
        for r in months[rng.integers(len(months))]:
            f = 0.025 if (ov in ('S1', 'S3') and eq < 0.85 * pk) else 0.05
            eq += f * eq * (r - hc); pk = max(pk, eq); n += 1
            if ov in ('S2', 'S3') and eq >= 1.5 * base:
                bank = 0.5 * (eq - base); pot += bank; eq -= bank; base = eq; pk = eq
            if eq + pot <= 50: dead = True; break
            if n >= n_tr: break
    return eq + pot, pot, dead


res = {}
for era in ('A', 'B'):
    for hc in (0.0, 0.06):
        for ov in ('S0', 'S1', 'S2', 'S3'):
            rng = np.random.default_rng(176); out = [path(M[era], rng, ov, hc) for _ in range(10000)]
            w = np.array([o[0] for o in out]); pot = np.array([o[1] for o in out]); dead = np.mean([o[2] for o in out])
            res[(era, hc, ov)] = (np.median(w), np.percentile(w, 10), np.percentile(w, 90), (w < 200).mean(), dead, np.median(pot))
for era in ('A', 'B'):
    for hc in (0.0, 0.06):
        print(f"\nera {era}, {'backtest' if hc == 0 else 'realistic'} edge, 3 years from $200: overlay | median | 10% worst | 10% best | P(end<$200) | P(<=$50) | median banked")
        for ov in ('S0', 'S1', 'S2', 'S3'):
            m, lo, hi, pl, pr, pt = res[(era, hc, ov)]; print(f"  {ov} | ${m:6.0f} | ${lo:5.0f} | ${hi:6.0f} | {pl:4.0%} | {pr:5.1%} | ${pt:5.0f}")


def helps(era, ov, hc=0.0):
    b, x = res[(era, hc, 'S0')], res[(era, hc, ov)]
    return x[1] >= 1.10 * b[1] and x[0] >= 0.90 * b[0] and x[4] <= b[4] + 1e-9


ok = [ov for ov in ('S1', 'S2', 'S3') if helps('A', ov)]
print(f"\nera A overlays that help: {ok}")
for ov in ok: print(f"  {ov} on era B: helps = {helps('B', ov)} | realistic stress era B: helps = {helps('B', ov, 0.06)}")
