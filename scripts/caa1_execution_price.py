"""CAA1 execution study (entry/exit order placement), per reports/PREREG_CAA1_EXECUTION_PRICE_V23_50.md."""
import pickle
import numpy as np, pandas as pd
P = pickle.load(open('reports/_intraday_cache/caa1_paths.pkl', 'rb'))
P = [p for p in P if len(p['cl']) > 16]
yr = np.array([pd.Timestamp(p['date']).year for p in P]); dev = yr <= 2022
out = []
def Pr(s=''): out.append(s); print(s)
def entry(p, k, w):
    s = p['d']; L = p['entry']; lim = L - s * 0.25 * k
    for j in range(w):
        if (s > 0 and p['lo'][j] <= lim - .25) or (s < 0 and p['hi'][j] >= lim + .25):
            return lim
    return None
def net(p, px, exit_px, cost): return p['d'] * (exit_px - px) - cost
Pr('# CAA1 execution study (signal and 15-minute horizon frozen)')
Pr(f'Signals with >= 16 bars of path: {len(P)}\n')
Pr('| Entry | Fill rate | Mean net / filled trade | Mean net / signal | Total 2020-22 (per signal) | Total 2023-25 | Missed-trade mean (at L) | Adopt? |')
Pr('|---|---|---|---|---|---|---|---|')
base = None
for k, w in ((0, 1), (0, 2), (1, 1), (1, 2), (2, 1), (2, 2), (4, 1), (4, 2)):
    r = np.zeros(len(P)); f = np.zeros(len(P), bool); miss = []
    for i, p in enumerate(P):
        px = entry(p, k, w)
        if px is None: miss.append(net(p, p['entry'], p['cl'][15], 1.10)); continue
        f[i] = True; r[i] = net(p, px, p['cl'][15], 1.10)
    d, v = r[dev].sum(), r[~dev].sum()
    if base is None: base = (d, v)
    adopt = '-' if (k, w) == (0, 1) else ('YES' if d > base[0] and v > base[1] and f.mean() >= .85 else 'no')
    Pr(f'| {k} tick better, {w} min | {f.mean():.1%} | {r[f].mean():+.2f} | {r.mean():+.2f} | {d:+.0f} | {v:+.0f} | {np.mean(miss) if miss else float("nan"):+.2f} | {adopt} |')
# exit variant X1 on the k=0, w=1 entry
r = []; xf = 0; n = 0
for p in P:
    px = entry(p, 0, 1)
    if px is None: r.append(0.0); continue
    n += 1; s = p['d']; lim = p['cl'][14] + s * 0.25
    if (s > 0 and p['hi'][15] >= lim + .25) or (s < 0 and p['lo'][15] <= lim - .25):
        xf += 1; r.append(net(p, px, lim, 0.85))
    else:
        r.append(net(p, px, p['cl'][15], 1.10))
r = np.array(r); Pr(f'\nX1 passive-limit exit at minute 14 (+1 tick), fallback market at 15: exit-limit fill rate {xf / n:.0%} | totals 2020-22 {r[dev].sum():+.0f} / 2023-25 {r[~dev].sum():+.0f} vs base {base[0]:+.0f} / {base[1]:+.0f}')
open('reports/CAA1_EXECUTION_PRICE_RESULTS.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
