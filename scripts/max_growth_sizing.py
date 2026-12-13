"""v23.199 per reports/PREREG_MAX_GROWTH_SIZING_V23_199.md."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
ns = {}; exec(compile(open('scripts/odm1t_protected_add.py').read().split('\nA, B = load()')[0], 'tadd', 'exec'), ns); TADD = ns['tadd']
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp, E0

V = pd.read_csv('data/cboe/VXN_History.csv'); V['DATE'] = pd.to_datetime(V.DATE); V = V.set_index('DATE').CLOSE.astype(float).sort_index()
vmed = V.rolling(250, min_periods=120).median()
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    for t in entries(S, era)[0]:
        x, u2, R, ep = TADD(t); e0 = t['a'][0][E0] * (1 if t['dir'] > 0 else -1); cost = (0.942 / 1e4 * ep) if era == 'A' else 1.5
        r1 = (x - e0 - cost) / R; r2 = ((x - u2 - cost) / R) if u2 is not None else 0.0
        d = t['day']; vx = V[V.index < d]; vm = vmed[vmed.index < d]
        vs = float(np.clip(vm.iloc[-1] / vx.iloc[-1], 0.5, 2.0)) if len(vx) and vm.iloc[-1] == vm.iloc[-1] else 1.0
        rows.append(dict(era=era, day=d, base=net_bp(t, sim(t)) / (0.25 * t['adr']), tadd=r1 + r2, nu=1 + (u2 is not None), vs=vs))
Z = pd.DataFrame(rows)
print('boundary: ODM1-T mean R', Z.groupby('era').base.mean().round(4).to_dict(), '| T-ADD', Z.groupby('era').tadd.mean().round(4).to_dict())


def sample(g, n=10000):
    idx = list(g.groupby(g.day.dt.to_period('M')).indices.values()); rng = np.random.default_rng(199)
    paths = [np.concatenate([idx[rng.integers(len(idx))] for _ in range(36)]) for _ in range(n)]
    L = max(len(x) for x in paths); I = np.zeros((n, L), int); M = np.zeros((n, L), bool)
    for k, x in enumerate(paths): I[k, :len(x)] = x; M[k, :len(x)] = True
    return I, M


def run(g, cfg, f, hc, I, M, start=500.0):
    col = 'base' if cfg == 'C0' else 'tadd'; nu = np.ones(len(g)) if cfg == 'C0' else g.nu.values
    r = (g[col].values - hc * nu)[I]; sc = (g.vs.values if cfg == 'C2' else np.ones(len(g)))[I]
    e = np.full(I.shape[0], start); dead = np.zeros(I.shape[0], bool)
    for j in range(I.shape[1]):
        live = M[:, j] & ~dead
        e = np.where(live, e + np.minimum(f * sc[:, j], 1.0) * e * r[:, j], e); dead |= live & (e <= 0.25 * start)
    return np.median(e), np.percentile(e, 10), np.percentile(e, 90), dead.mean()


def actual(g, cfg, f, start=500.0):
    col = 'base' if cfg == 'C0' else 'tadd'; e = start; pk = start; dd = 0
    for r, v in zip(g[col].values, g.vs.values if cfg == 'C2' else np.ones(len(g))):
        e += min(f * v, 1) * e * r; pk = max(pk, e); dd = min(dd, e / pk - 1)
        if e <= 0.25 * start: return 'ruined', dd
    return f'${e:,.0f}', dd


F = [0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.10, 0.12]; out = {}
for era, g in Z.groupby('era'):
    g = g.sort_values('day').reset_index(drop=True); I, M = sample(g)
    print(f"\n=== era {era} | from $500, 36 months: backtest median / 10% worst / 10% best / ruin || realistic median / ruin || actual order / worst drop ===")
    for cfg in ('C0', 'C1', 'C2'):
        for f in F:
            a = run(g, cfg, f, 0.0, I, M); b = run(g, cfg, f, 0.06, I, M); fin, dd = actual(g, cfg, f); out[(era, cfg, f)] = (a, b)
            print(f"  {cfg} {f:4.0%}: ${a[0]:>8,.0f} / ${a[1]:>6,.0f} / ${a[2]:>9,.0f} / {a[3]:5.1%} || ${b[0]:>7,.0f} / {b[3]:5.1%} || {fin} / {dd:.0%}")
cands = [(k, v) for k, v in out.items() if k[0] == 'A' and v[1][3] <= 0.10]
sel = max(cands, key=lambda kv: kv[1][0][0])[0]; _, cfg, f = sel
vb = out[('B', cfg, f)]; ref = out[('B', 'C1', 0.04)] if ('B', 'C1', 0.035) not in out else out[('B', 'C1', 0.035)]
ref35 = None
I, M = sample(Z[Z.era == 'B'].sort_values('day').reset_index(drop=True))
gB = Z[Z.era == 'B'].sort_values('day').reset_index(drop=True); ref35 = run(gB, 'C1', 0.035, 0.0, I, M)
print(f"\nselected on era A: {cfg} at {f:.0%} | era B median ${vb[0][0]:,.0f} vs T-ADD 3.5% ${ref35[0]:,.0f}; realistic ruin {vb[1][3]:.1%} "
      f"-> {'PASS' if vb[0][0] >= ref35[0] and vb[1][3] <= 0.10 else 'FAIL'}")
for era in 'AB':
    for cfg in ('C0', 'C1', 'C2'):
        bt = max(F, key=lambda f: out[(era, cfg, f)][0][0]); rl = max(F, key=lambda f: out[(era, cfg, f)][1][0])
        print(f"growth-maximising f, era {era} {cfg}: backtest {bt:.0%}, realistic {rl:.0%}")
