"""CAA1 placebo tests, per reports/PREREG_CAA1_PLACEBO_V23_53.md."""
import sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
import engine.live_signals as LS
from engine.corpus import load_continuous_front_month
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_range_rth_volatility_evidence_gathering import build_daily_overnight_range
rng = np.random.default_rng(5)
full = load_continuous_front_month(roll_adjust=True); full = full[full.index < pd.Timestamp('2026-01-01', tz='UTC')]
rth = to_rth(full); rth['trade_date'] = rth.index.date
hi = rth.groupby('trade_date').high.max(); lo = rth.groupby('trade_date').low.min(); ds = sorted(hi.index)
PH = {ds[i]: hi[ds[i - 1]] for i in range(1, len(ds))}; PL = {ds[i]: lo[ds[i - 1]] for i in range(1, len(ds))}
rth['vol_ratio'] = rth.volume / rth.volume.rolling(20 * 390, min_periods=390).mean().shift(1)
vth = LS.mnq_caa1_causal_vol_threshold(rth['vol_ratio'])
o = build_daily_overnight_range(full, rth); o['a'] = o.overnight_range.shift(1).rolling(20).mean(); dr = o.overnight_range / o.a
ot = LS.mnq_caa1_causal_orange_threshold(dr); okday = {d.date() for d in dr.index if np.isfinite(dr[d]) and np.isfinite(ot.get(d, np.nan)) and dr[d] <= ot[d]}
c = rth.close.to_numpy(); op = rth.open.to_numpy(); td = rth.trade_date.to_numpy(); idx = rth.index
def fwd(i, s):
    return s * (c[i + 15] - c[i]) - 1.5 if i + 15 < len(c) and td[i + 15] == td[i] else np.nan
def run_levels(shift):
    r = rth.copy(); rngp = {d: PH[d] - PL[d] for d in PH}
    r['prior_day_high'] = r.trade_date.map(lambda d: PH.get(d, np.nan) + shift * rngp.get(d, np.nan))
    r['prior_day_low'] = r.trade_date.map(lambda d: PL.get(d, np.nan) + shift * rngp.get(d, np.nan))
    ev = LS.find_absorption_tests_causal(r, vth); ev = ev[ev.test_dir != 0]
    pos = np.flatnonzero(rth.index.isin(ev.index))
    out = [(idx[i], int(ev.test_dir.loc[idx[i]]), fwd(i, int(ev.test_dir.loc[idx[i]]))) for i in pos if td[i] in okday]
    return pd.DataFrame(out, columns=['ts', 'dir', 'net']).dropna()
def summ(D): h1 = D[D.ts.dt.year <= 2022].net; h2 = D[D.ts.dt.year >= 2023].net; return D.net.mean(), len(D), h1.mean(), h2.mean()
REAL = run_levels(0.0); r0 = summ(REAL)
out = []
def Pr(s=''): out.append(s); print(s)
Pr('# CAA1 placebo tests (market entry, cost 1.5, 15-bar hold, 2020-2025)\n')
Pr('| Construction | n | Mean net pt | 2020-22 | 2023-25 |'); Pr('|---|---|---|---|---|')
Pr(f'| REAL prior-day levels | {r0[1]} | {r0[0]:+.2f} | {r0[2]:+.2f} | {r0[3]:+.2f} |')
p1 = {}
for s in (-0.5, -0.25, 0.25, 0.5):
    D = run_levels(s); p1[s] = summ(D); Pr(f'| P1 levels shifted {s:+.2f} x range | {p1[s][1]} | {p1[s][0]:+.2f} | {p1[s][2]:+.2f} | {p1[s][3]:+.2f} |')
# P2 random timing on real signal days/directions
pos_of = {t: i for i, t in enumerate(idx)}
day_idx = pd.Series(np.arange(len(idx))).groupby(td).apply(list).to_dict()
real_pos = [(pos_of[t], d) for t, d in zip(REAL.ts, REAL.dir)]
perm = []
for _ in range(200):
    v = []
    for i, d in real_pos:
        cand = [j for j in day_idx[td[i]] if abs(j - i) >= 30 and j + 15 < len(c) and td[j + 15] == td[j]]
        if cand: v.append(fwd(rng.choice(cand), d))
    perm.append(np.nanmean(v))
perm = np.array(perm)
Pr(f'| P2 random timing (same days and directions), 200 perms | {len(real_pos)} | mean {perm.mean():+.2f} (95th pct {np.percentile(perm, 95):+.2f}) | | |')
# P3 generic heavy-volume minutes, bar direction, not within 30 min of a real signal
hv = (rth.vol_ratio >= vth).to_numpy(); realset = set(p for p, _ in real_pos); seen = set(); g = []
for i in np.flatnonzero(hv):
    if td[i] not in okday or any(abs(i - k) < 30 for k in realset if td[k] == td[i]): continue
    s = int(np.sign(c[i] - op[i]))
    if s == 0 or (td[i], s) in seen: continue
    seen.add((td[i], s)); g.append((idx[i], s, fwd(i, s)))
G = pd.DataFrame(g, columns=['ts', 'dir', 'net']).dropna(); p3 = summ(G)
Pr(f'| P3 generic heavy-volume minute (bar direction) | {p3[1]} | {p3[0]:+.2f} | {p3[2]:+.2f} | {p3[3]:+.2f} |')
pass1 = all(r0[0] > p1[s][0] and (r0[2] - p1[s][2]) > 0 and (r0[3] - p1[s][3]) > 0 for s in p1)
pass2 = r0[0] > np.percentile(perm, 95); pass3 = r0[0] > p3[0]
Pr(f'\nPASS checks: P1 (beats every shifted level in both halves) {pass1} | P2 (above the 95th pct of random timing) {pass2} | P3 (beats generic heavy volume) {pass3}')
Pr(f'Real by side: ' + ', '.join(f'{"LONG" if k > 0 else "SHORT"} {g.net.mean():+.2f} (n{len(g)})' for k, g in REAL.groupby('dir')))
for s in (-0.25, 0.25):
    D = run_levels(s); Pr(f'Shift {s:+.2f} by side: ' + ', '.join(f'{"LONG" if k > 0 else "SHORT"} {g.net.mean():+.2f} (n{len(g)})' for k, g in D.groupby('dir')))
open('reports/CAA1_PLACEBO_RESULTS.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
