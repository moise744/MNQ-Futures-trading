"""v23.193 per reports/PREREG_TADD_SEC_REALISM_V23_193.md: ODM1-T-ADD on 1-second trade prices (2020, 2026)."""
import os, pickle, sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load, to_sessions
from odm1t_levers import entries, sim, net_bp, E0
ns = {}; exec(compile(open('scripts/odm1t_protected_add.py').read().split('\nA, B = load()')[0], 'tadd', 'exec'), ns); TADD = ns['tadd']
PANEL = 'reports/_mbo_cache/sec_panel/{}.parquet'


def bar_R(t):
    x, u2, R, ep = TADD(t); e0 = t['a'][0][E0] * (1 if t['dir'] > 0 else -1)
    base = net_bp(t, sim(t)) / (0.25 * t['adr'])
    return base, (x - e0 - 1.5) / R + (((x - u2 - 1.5) / R) if u2 is not None else 0.0), u2


def sec_R(t, add_delay=0, add=True):
    f = PANEL.format(t['day'].strftime('%Y-%m-%d'))
    if not os.path.exists(f): return None
    P = pd.read_parquet(f); lp = P.lp.values; n = P.n.values; d = t['dir']
    k = 5 * 60
    while k < len(lp) and n[k] == 0: k += 1
    if k >= len(lp) or np.isnan(lp[k]): return None
    s = lp * d; e0 = s[k]; R = 0.25 * t['adr'] / 1e4 * lp[k]; stop = e0 - R; best = e0; u2 = None; trig = None
    for j in range(k, len(s)):
        if add and trig is not None and u2 is None and j >= trig and n[j] > 0 and not np.isnan(s[j]): u2 = s[j]
        if s[j] <= stop:
            x = s[min(j + 1, len(s) - 1)]; break
        if (j + 1) % 60 == 0 and j > k:
            best = max(best, s[j]); stop = max(stop, best - R)
            if add and trig is None and s[j] >= e0 + R and j + 1 + add_delay < len(s) - 1: trig = j + 1 + add_delay
    else:
        x = s[-1]
    return (x - e0 - 1.5) / R + (((x - u2 - 1.5) / R) if u2 is not None else 0.0), (None if u2 is None else (u2 - e0) / R)


A, B = load(); T20 = [t for t in entries(B, 'B')[0] if t['day'].year == 2020]
M = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))
X = pd.concat([M['old'][M['old'].index >= '2025-01-01'], M['new']]); X = X[~X.index.duplicated()].sort_index()
R6 = X.between_time('09:30', '15:59'); R6 = R6[R6.index.dayofweek < 5]
T26 = [t for t in entries(to_sessions(R6, ['open', 'high', 'low', 'close']), 'B')[0]
       if t['day'] >= pd.Timestamp('2026-01-01') and not (pd.Timestamp('2026-03-10') <= t['day'] <= pd.Timestamp('2026-03-20'))]
rows = []
for yr, T in (('2020', T20), ('2026', T26)):
    for t in T:
        p = sec_R(t)
        if p is None: continue
        b0, b1, bu = bar_R(t); s0, _ = sec_R(t, add=False); s1, su = p
        r = dict(yr=yr, day=t['day'].date(), bar_odm1t=b0, sec_odm1t=s0, bar_tadd=b1, sec_tadd=s1, bar_add=bu is not None, sec_add=su is not None)
        if bu is not None and su is not None:
            e0b = t['a'][0][E0] * (1 if t['dir'] > 0 else -1); r['add_slip_R'] = su - (bu - e0b) / (0.25 * t['adr'] / 1e4 * t['a'][0][E0])   # add price above entry, seconds minus 1-minute, in R
        for dl in (5, 30): r[f'sec_tadd_d{dl}'] = sec_R(t, dl)[0]
        rows.append(r)
D = pd.DataFrame(rows)
for lab, g in list(D.groupby('yr')) + [('pooled', D)]:
    gt = g.sec_tadd.mean() - g.bar_tadd.mean(); go = g.sec_odm1t.mean() - g.bar_odm1t.mean()
    print(f"{lab}: n {len(g)} | T-ADD 1-min {g.bar_tadd.mean():+.3f}R vs seconds {g.sec_tadd.mean():+.3f}R, gap {gt:+.3f}R | ODM1-T gap {go:+.3f}R | "
          f"adds 1-min {g.bar_add.sum()} / seconds {g.sec_add.sum()} | add fill vs 1-min price {g.add_slip_R.mean():+.3f}R (n {g.add_slip_R.notna().sum()}) | "
          f"add delay 5 s {g.sec_tadd_d5.mean():+.3f}R, 30 s {g.sec_tadd_d30.mean():+.3f}R")
gap = D.sec_tadd.mean() - D.bar_tadd.mean()
print(f"pooled gap {gap:+.3f}R -> {'REALISTIC' if abs(gap) <= 0.035 else 'FLAG'}; per-trade |gap| median {np.median(np.abs(D.sec_tadd - D.bar_tadd)):.3f}R")
