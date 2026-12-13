"""v24.24 per reports/PREREG_ODM1T_DEEP_V24_24.md. Frozen ODM1-T entries (Databento MNQ 2020-25 + Jan-May 2026 descriptive)."""
import json, os, pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from odm1t_levers import entries, sim, net_bp, E0, END
from engine.ml import data
from two_era_rule_library import to_sessions

rng = np.random.default_rng(0)
S = dict(data.sessions()['B'])
D6 = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
S.update(to_sessions(pd.concat([g for k, g in D6.items() if k.year == 2026]).sort_index(), ['open', 'high', 'low', 'close']))
T, _ = entries(S, 'B')
PAN = 'reports/_mbo_cache/sec_panel'


def mirror(t):
    o, h, l, c = t['a']; d = t['dir']
    return (o, h, l, c) if d > 0 else (-o, -l, -h, -c), 0.25 * t['adr'] / 1e4 * t['a'][0][E0]


def sim_manual(t, N):
    (O, H, L, C), R = mirror(t); e0 = O[E0]; stop = e0 - R
    for i in range(E0, END + 1):
        if L[i] <= stop: return [(e0, min(O[i], stop))]
        if (i - E0 + 1) % N == 0: stop = max(stop, C[E0:i + 1].max() - R)
    return [(e0, C[END])]


def sim_native(t, k, mode):
    (O, H, L, C), R = mirror(t); kR = k * R; e0 = O[E0]; stop = e0 - kR; best = e0
    for i in range(E0, END + 1):
        if O[i] <= stop: return [(e0, O[i])]
        if mode == 'opt':
            if L[i] <= stop: return [(e0, stop)]
            best = max(best, H[i]); stop = max(stop, best - kR)
        else:
            best = max(best, H[i]); s2 = max(stop, best - kR)
            if L[i] <= s2: return [(e0, s2)]
            stop = s2
    return [(e0, C[END])]


# sims return legs in the same mirrored space as the frozen sim(); net_bp handles both directions
rows = []
for t in T:
    r = dict(day=pd.Timestamp(t['day']), dir=t['dir'], adr=t['adr'], ep=t['a'][0][E0],
             A0=net_bp(t, sim(t)) / (0.25 * t['adr']))
    r['A0_manual1'] = net_bp(t, sim_manual(t, 1)) / (0.25 * t['adr'])
    for N in (5, 15, 30, 60): r[f'A2_{N}'] = net_bp(t, sim_manual(t, N)) / (0.25 * t['adr'])
    for k, lab in ((1.0, 'A1'), (1.25, 'A1b')):
        for m in ('opt', 'cons'): r[f'{lab}_{m}'] = net_bp(t, sim_native(t, k, m)) / (0.25 * t['adr'])
    rows.append(r)
X = pd.DataFrame(rows); X['y'] = X.day.dt.year
B = X[X.y <= 2025].copy(); B['half'] = np.where(B.y <= 2022, '2020-22', '2023-25')
assert np.allclose(X.A0, X.A0_manual1), 'manual N=1 must equal the frozen sim'
print(f"boundary: frozen ODM1-T 2020-25 n {len(B)} mean {B.A0.mean():+.4f}R (published +0.1355R / 444); manual N=1 == frozen sim on all {len(X)} trades")
cols = ['A0', 'A2_5', 'A2_15', 'A2_30', 'A2_60', 'A1_opt', 'A1_cons', 'A1b_opt', 'A1b_cons']
tab = pd.DataFrame({c: {'2020-25': B[c].mean(), **B.groupby('half')[c].mean().to_dict(), '2026 Jan-May': X[X.y == 2026][c].mean(),
                        'win%': (B[c] > 0).mean() * 100, 'worst': B[c].min(), 'best': B[c].max()} for c in cols}).T.round(3)
print('\nPart A (1-minute bars), mean net R per trade:\n', tab.to_string())

# --- A3 second resolution ---
def sec_methods(t):
    f = f"{PAN}/{t['day'].strftime('%Y-%m-%d') if hasattr(t['day'], 'strftime') else pd.Timestamp(t['day']).strftime('%Y-%m-%d')}.parquet"
    if not os.path.exists(f): return None
    P = pd.read_parquet(f, columns=['lp', 'n']); lp = P.lp.ffill().values; n = P.n.values
    k = 300
    while k < len(lp) and n[k] == 0: k += 1
    if k >= len(lp) or np.isnan(lp[k]): return None
    s = lp * t['dir']; e0 = s[k]; Rb = 0.25 * t['adr']; R = Rb / 1e4 * lp[k]; cost = 1.5 / lp[k] * 1e4; out = {}
    def fin(x): return ((x - e0) / lp[k] * 1e4 - cost) / Rb
    # A0 on seconds: trail updated at each minute end from that second's price (minute close)
    stop = e0 - R; best = e0; res = None
    for j in range(k, len(s)):
        if s[j] <= stop: res = fin(s[min(j + 1, len(s) - 1)]); break
        if (j + 1) % 60 == 0: best = max(best, s[j]); stop = max(stop, best - R)
    out['A0'] = res if res is not None else fin(s[-1])
    for kk, lab in ((1.0, 'A1'), (1.25, 'A1b')):
        stop = e0 - kk * R; best = e0; res = None
        for j in range(k, len(s)):
            if s[j] <= stop: res = fin(s[min(j + 1, len(s) - 1)]); break
            best = max(best, s[j]); stop = max(stop, best - kk * R)
        out[lab] = res if res is not None else fin(s[-1])
    return out


SR = []
for t in T:
    y = pd.Timestamp(t['day']).year
    if y in (2020, 2026):
        r = sec_methods(t)
        if r: SR.append(dict(y=y, bar_A0=net_bp(t, sim(t)) / (0.25 * t['adr']), bar_A1o=net_bp(t, sim_native(t, 1.0, 'opt')) / (0.25 * t['adr']),
                             bar_A1c=net_bp(t, sim_native(t, 1.0, 'cons')) / (0.25 * t['adr']), **{f'sec_{k}': v for k, v in r.items()}))
SR = pd.DataFrame(SR)
print(f"\nA3 seconds (trades with a 1-second panel: {len(SR)}; by year {SR.y.value_counts().to_dict()}):\n", SR.groupby('y').mean().round(3).to_string(), '\n pooled:\n', SR.drop(columns='y').mean().round(3).to_string())

# --- Part C edge health ---
print('\nPart C: A0 mean R by year', X.groupby('y').A0.agg(['mean', 'size']).round(3).to_dict('index'))
print('  by direction and half:', B.groupby(['half', 'dir']).A0.mean().round(3).to_dict())
roll = B.A0.rolling(100).mean(); print(f'  rolling 100-trade mean R: min {roll.min():+.3f}, max {roll.max():+.3f}, last (end 2025) {roll.iloc[-1]:+.3f}')
late, early = X[X.y >= 2024].A0.values, X[(X.y <= 2023)].A0.values
bs = [rng.choice(late, len(late)).mean() - rng.choice(early, len(early)).mean() for _ in range(5000)]
print(f'  2024-26 minus 2020-23: {late.mean() - early.mean():+.3f}R, 95% CI {np.percentile(bs, 2.5):+.3f} to {np.percentile(bs, 97.5):+.3f}')

# --- Part D $500 feasibility ---
X['R_usd'] = 0.25 * X.adr / 1e4 * X.ep * 2
print('\nPart D: 1R per micro ($) by year (median):', X.groupby('y').R_usd.median().round(0).to_dict())
P_NOW = float(X[X.y == 2026].ep.iloc[-1]); X['R_usd_now'] = 0.25 * X.adr / 1e4 * P_NOW * 2
for cap in (25, 50, 100):
    g = B[X.loc[B.index, 'R_usd_now'] <= cap]
    print(f'  at today\'s price ({P_NOW:,.0f}): days with 1R <= ${cap}: {len(g)} of {len(B)} ({len(g) / len(B):.0%}), their mean R {g.A0.mean() if len(g) else float("nan"):+.3f}')
B['m'] = B.day.dt.to_period('M'); months = [g for _, g in B.groupby('m')]
for X_pct in (5, 10, 20):
    ends = []
    for _ in range(4000):
        eq = 500.0
        for g in (months[i] for i in rng.integers(0, len(months), 36)):
            for r in g.itertuples():
                Rd = X.loc[r.Index, 'R_usd_now']; n = int(X_pct / 100 * eq // Rd)
                if n >= 1: eq += n * Rd * (r.A0 - 0.06)
        ends.append(eq)
    e = np.array(ends)
    print(f'  rule "trade only if 1 micro 1R <= {X_pct}% of equity", from $500, 36 months, realistic edge: median ${np.median(e):,.0f}, 10% worst ${np.percentile(e, 10):,.0f}, 10% best ${np.percentile(e, 90):,.0f}, P(<=125) {np.mean(e <= 125):.1%}, P(never traded/flat) {np.mean(e == 500):.1%}')
json.dump(dict(partA=tab.to_dict(), seconds=SR.groupby('y').mean().to_dict()), open('reports/odm1t_deep_v24_24.json', 'w'), indent=1, default=float)
