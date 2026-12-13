"""v23.131 DESCRIPTIVE (no pass/fail; not a strategy test): where does MBO flow information go? 2020 only.
Gross signed move (pts) after the M1/M3/M4/M5 signals of v23.130 at 1, 5, 10, 30, 60 s (entry = price at the signal second itself, i.e.
zero latency, an upper bound). Same causal thresholds as v23.130."""
import glob
import numpy as np, pandas as pd
W = 30; LAGS = (1, 5, 10, 30, 60)
files = sorted(glob.glob('reports/_mbo_cache/sec_panel/2020-*.parquet')); hist = {k: [] for k in ('F', 'L', 'W')}; out = []
for f in files:
    P = pd.read_parquet(f); lp = P.lp.ffill().values
    if np.isnan(lp).all(): continue
    roll = lambda c: P[c].rolling(W, min_periods=W).sum().values
    F = roll('bv') - roll('sv'); L = roll('lbv') - roll('lsv'); S = roll('swb') - roll('sws'); Wd = (roll('canb') - roll('addb')) - (roll('cana') - roll('adda'))
    mv = lp - np.concatenate([np.full(W - 1, np.nan), lp[:-(W - 1)]])
    th = {k: (np.nanquantile(np.concatenate(v[-20:]), 0.99) if len(v) >= 20 else None) for k, v in hist.items()}
    for k, a in (('F', F), ('L', L), ('W', Wd)): hist[k].append(np.abs(a[~np.isnan(a)]))
    if th['F'] is None: continue
    sig = {'M1': ((np.abs(F) > th['F']) & (np.sign(mv) == np.sign(F)) & (mv != 0), np.sign(F)), 'M3': (np.abs(L) > th['L'], np.sign(L)),
           'M4': (np.abs(S) >= 3, np.sign(S)), 'M5': (np.abs(Wd) > th['W'], -np.sign(Wd))}
    n = len(lp)
    for m, (c, d) in sig.items():
        t = np.flatnonzero(np.nan_to_num(c).astype(bool)); t = t[t + 60 < n]
        for lag in LAGS: out.append((m, lag, np.nanmean(d[t] * (lp[t + lag] - lp[t])), len(t)))
O = pd.DataFrame(out, columns=['m', 'lag', 'g', 'n']); O['w'] = O.g * O.n
R = O.groupby(['m', 'lag']).apply(lambda x: x.w.sum() / x.n.sum()).unstack().round(3)
print('mean gross signed move (pts) after the signal, zero latency, by seconds after the signal:'); print(R.to_string())
