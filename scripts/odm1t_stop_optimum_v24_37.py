"""v24.37 per reports/PREREG_ODM1T_STOP_OPTIMUM_V24_37.md: data-chosen stop/trail width for ODM1-T (Databento only)."""
import pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from scipy import stats
from odm1t_levers import sim, net_bp, E0, END
from odm1t_mid_tier import tiers
from engine.ml import data
from two_era_rule_library import to_sessions

KS = [0.10, 0.15, 0.20, 0.25, 0.35, 0.50, 0.75, 1.00, 1.50]; MS = [1, 2, None]


def simk(t, k, m):
    o, h, l, c = t['a']; d = t['dir']
    O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
    R = k * t['adr'] / 1e4 * o[E0]; e0 = O[E0]; stop = e0 - R; best = e0
    for i in range(E0, END + 1):
        if L[i] <= stop: return [(e0, min(O[i], stop))]
        if m is not None:
            best = max(best, C[i]); stop = max(stop, best - m * R)
    return [(e0, C[END])]


S = dict(data.sessions()['B'])
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
S.update(to_sessions(pd.concat([g for k, g in D.items() if k.year == 2026]).sort_index(), ['open', 'high', 'low', 'close']))
rows = []
for t in tiers(S, 'B'):
    if t['tier'] != 'TOP': continue
    r = dict(day=pd.Timestamp(t['day']), adr=t['adr'], px=t['a'][0][E0], ref=net_bp(t, sim(t)) / (0.25 * t['adr']))
    for k in KS:
        for m in MS: r[(k, m)] = net_bp(t, simk(t, k, m)) / (k * t['adr'])
    rows.append(r)
T = pd.DataFrame(rows); T['y'] = T.day.dt.year
H = T[T.y <= 2025]
assert len(H) == 444 and abs(H[(0.25, 1)].mean() - 0.1355) < 5e-4 and np.allclose(T[(0.25, 1)], T.ref)
print(f'boundary OK: k0.25 m1 == ODM1-T on {len(T)} trades, 2020-25 {H[(0.25,1)].mean():+.4f} R')
A, B, F = T[T.y <= 2022], T[(T.y >= 2023) & (T.y <= 2025)], T[T.y == 2026]
G = pd.DataFrame([dict(k=k, trail='none' if m is None else f'{m}x', A=A[(k, m)].mean(), B=B[(k, m)].mean(), all=H[(k, m)].mean(),
                       F=F[(k, m)].mean(), win=(H[(k, m)] > 0).mean(), worst=H[(k, m)].min(),
                       usd_yr=H[(k, m)].sum() * 15 / 5.5) for m in MS for k in KS])
pd.set_option('display.width', 200)
print(G.round(3).to_string(index=False))
best = None
for m in MS:
    for j, k in enumerate(KS):
        if j == 0 or j == len(KS) - 1: continue
        if A[(KS[j - 1], m)].mean() > 0 and A[(KS[j + 1], m)].mean() > 0 and (best is None or A[(k, m)].mean() > A[best].mean()):
            best = (k, m)
x = B[best] - B[(0.25, 1)]
p = stats.ttest_1samp(x, 0, alternative='greater').pvalue
ok = p < .10 and B[best].mean() > 0
print(f'\nselected on 2020-22 (neighbour-gated): k {best[0]} trail {best[1]} -> A {A[best].mean():+.3f} R')
print(f'check 2023-25: {B[best].mean():+.3f} R vs base {B[(0.25,1)].mean():+.3f}, paired p {p:.3f} -> {"PASS (forward only)" if ok else "FAIL"}')
s = H[best]; run = (s <= 0).astype(int); lr = run.groupby((run == 0).cumsum()).sum().max()
print(f'selected 2020-25: mean {s.mean():+.3f} R, win {(s>0).mean():.0%}, avg win {s[s>0].mean():+.2f}, avg loss {s[s<0].mean():+.2f}, worst {s.min():+.2f}, best {s.max():+.2f}, longest losing run {lr}')
print('by year:', H[best].groupby(H.y).mean().round(3).to_dict(), '| 2026:', round(F[best].mean(), 3))
stop_pts = best[0] * T.adr.median() / 1e4 * 29649
print(f'stop at today price ~{stop_pts:.0f} pts -> $15 risk = ${15/stop_pts:.3f} per index point ({15/stop_pts/2:.2f} MNQ micros)')
