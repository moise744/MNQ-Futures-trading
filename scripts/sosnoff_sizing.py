"""v23.198 per reports/PREREG_SOSNOFF_SIZING_V23_198.md: position-sizing rules on the frozen ODM1-T trades, $200 start."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp

V = pd.read_csv('data/cboe/VXN_History.csv'); V['DATE'] = pd.to_datetime(V.DATE); V = V.set_index('DATE').CLOSE.astype(float).sort_index()
vmed = V.rolling(250, min_periods=120).median()
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    for t in entries(S, era)[0]:
        d = t['day']; prev = V[V.index < d]; vx = prev.iloc[-1] if len(prev) else np.nan; vm = vmed[vmed.index < d].iloc[-1] if len(prev) else np.nan
        rows.append(dict(era=era, day=d, R=net_bp(t, sim(t)) / (0.25 * t['adr']), strong=bool(t['strong']), vscale=float(np.clip(vm / vx, 0.5, 2.0)) if vx == vx and vm == vm else 1.0))
Z = pd.DataFrame(rows)
print('boundary: mean R', Z.groupby('era').R.mean().round(4).to_dict(), '(ODM1-T +0.1963 / +0.1355) | VXN scale median', Z.groupby('era').vscale.median().round(2).to_dict())
ga = Z[Z.era == 'A'].R; kelly = ga.mean() / ga.var(); print(f"era-A Kelly f* = {kelly:.1%} per 1R (applied unchanged to era B)")


def path(R, strong, vs, rule):
    e = 200.0; peak = 200.0; dd = 0.0; dead = False; f_lvl = [0.025, 0.035, 0.05]; lvl = 0; chk = e; mart = 0.01
    for i, (r, s, v) in enumerate(zip(R, strong, vs)):
        if rule == 'S0': f = 0.05
        elif rule == 'K1': f = kelly
        elif rule == 'K2': f = kelly / 2
        elif rule == 'K4': f = kelly / 4
        elif rule == 'V1': f = 0.05 * v
        elif rule == 'C2': f = 0.10 if s else 0.05
        elif rule == 'P1':
            if i and i % 18 == 0:
                lvl = min(lvl + 1, 2) if e > chk else max(lvl - 1, 0); chk = e
            f = f_lvl[lvl]
        elif rule == 'M1': f = min(mart, 1.0)
        e += min(f, 1.0) * e * r
        if rule == 'M1': mart = 0.01 if r > 0 else mart * 2
        peak = max(peak, e); dd = min(dd, e / peak - 1)
        if e <= 50: dead = True; break
    return e, dead, dd


def sample(g, n=10000):
    """Common bootstrap paths per era (36 whole months), padded into arrays; mask marks real trades."""
    idx = list(g.groupby(g.day.dt.to_period('M')).indices.values()); rng = np.random.default_rng(198)
    paths = [np.concatenate([idx[rng.integers(len(idx))] for _ in range(36)]) for _ in range(n)]
    L = max(len(x) for x in paths); I = np.zeros((n, L), int); M = np.zeros((n, L), bool)
    for k, x in enumerate(paths): I[k, :len(x)] = x; M[k, :len(x)] = True
    return I, M


def mc(g, rule, hc, I, M):
    R = g.R.values[I] - hc; St = g.strong.values[I]; Vs = g.vscale.values[I]; n, L = I.shape
    e = np.full(n, 200.0); dead = np.zeros(n, bool); lvl = np.zeros(n, int); chk = e.copy(); cnt = np.zeros(n, int); mart = np.full(n, 0.01)
    lv = np.array([0.025, 0.035, 0.05])
    for j in range(L):
        live = M[:, j] & ~dead
        if rule == 'S0': f = np.full(n, 0.05)
        elif rule in ('K1', 'K2', 'K4'): f = np.full(n, kelly / {'K1': 1, 'K2': 2, 'K4': 4}[rule])
        elif rule == 'V1': f = 0.05 * Vs[:, j]
        elif rule == 'C2': f = np.where(St[:, j], 0.10, 0.05)
        elif rule == 'P1':
            step = live & (cnt > 0) & (cnt % 18 == 0)
            lvl = np.where(step, np.where(e > chk, np.minimum(lvl + 1, 2), np.maximum(lvl - 1, 0)), lvl); chk = np.where(step, e, chk)
            f = lv[lvl]
        elif rule == 'M1': f = np.minimum(mart, 1.0)
        e = np.where(live, e + np.minimum(f, 1.0) * e * R[:, j], e)
        if rule == 'M1': mart = np.where(live, np.where(R[:, j] > 0, 0.01, mart * 2), mart)
        cnt = cnt + live; dead |= live & (e <= 50)
    return np.median(e), np.percentile(e, 10), np.percentile(e, 90), dead.mean()


RULES = [('S0', 'fixed 5%'), ('K1', 'full Kelly'), ('K2', 'half Kelly'), ('K4', 'quarter Kelly'), ('V1', 'VXN-scaled 5%'),
         ('P1', 'prove-concept tranches'), ('C2', 'conviction 2x'), ('M1', 'martingale (illustration)')]
res = {}
for era, g in Z.groupby('era'):
    g = g.sort_values('day').reset_index(drop=True); I, M = sample(g)
    print(f"\n=== era {era} ({len(g)} trades) | 36 months from $200: median / 10% worst / 10% best / P(<=$50) | realistic median / ruin | actual order final / worst drop ===")
    for k, lab in RULES:
        a = mc(g, k, 0.0, I, M); b = mc(g, k, 0.06, I, M); fin, d, dd = path(g.R.values, g.strong.values, g.vscale.values, k); res[(era, k)] = a
        print(f"  {k} {lab:26s}: ${a[0]:>7,.0f} / ${a[1]:>6,.0f} / ${a[2]:>8,.0f} / {a[3]:5.1%} | ${b[0]:>6,.0f} / {b[3]:5.1%} | "
              f"{'ruined' if d else f'${fin:,.0f}'} / {dd:.0%}")
for k in ('V1', 'P1'):
    ok = [res[(e, k)][0] >= res[(e, 'S0')][0] and res[(e, k)][3] <= res[(e, 'S0')][3] + 0.01 for e in 'AB']
    print(f"{k}: era A {ok[0]} | era B {ok[1]} -> {'PASS' if all(ok) else 'FAIL'}")
