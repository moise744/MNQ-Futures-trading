"""CAA2-ETH: the CAA1 absorption-continuation rule applied to MNQ's OVERNIGHT session (v22.533). New hypothesis ID; CAA1
itself is untouched. Pre-registered before any result:
- Session for trade date D: ETH = D-1 18:00 ET -> D 09:29 ET (24h Databento bars; 2026 MBO-reconstructed prices only).
- Levels: the prior RTH session's high/low (the same objective levels as CAA1); tolerance = 10% of that prior RTH range.
- Volume: vol_ratio = bar volume / mean volume of the same ETH minute-of-session over the prior 20 ETH sessions (causal);
  heavy = vol_ratio above the top-tercile of all ETH bars in the prior 40 sessions (causal).
- Signal: heavy bar with high in [prior_high - tol, prior_high) -> LONG; low in (prior_low, prior_low + tol] -> SHORT;
  at most once per level per session; entry at the bar close; exit at the close 15 bars later (contiguous minutes).
- Cost 2.0 pt (thinner overnight book). E1 = all sessions; E2 = prior RTH range in its causal bottom tercile (20 sessions).
- DEV 2020-22 / VAL 2023-25 / 2026. Pass: net > 0 and p(net) < .05 in both DEV and VAL (E1 primary)."""
import sys; sys.path.insert(0, '.')
import numpy as np, pandas as pd
from scipy import stats
from scripts.wsgta_method_backtest import load
d = load(); M = pd.concat([d['old'], d['new']]); M = M[~M.index.duplicated()].sort_index()
t = M.index.time; rthmask = (t >= pd.Timestamp('09:30').time()) & (t <= pd.Timestamp('15:59').time())
R = M[rthmask]; rd = R.groupby(R.index.date).agg(h=('high', 'max'), l=('low', 'min'), n=('close', 'size')); rd = rd[rd.n >= 380]
days = list(rd.index); prng = (rd.h - rd.l)
hist_prof, hist_ratios, trades = [], [], []
for k in range(1, len(days)):
    D0, D1 = days[k - 1], days[k]
    s = pd.Timestamp(f'{D0} 18:00', tz='America/New_York'); e = pd.Timestamp(f'{D1} 09:29', tz='America/New_York')
    w = M.loc[s:e]
    if len(w) < 600: continue
    mins = ((w.index - s).total_seconds() // 60).astype(int).to_numpy(); vol = w.volume.to_numpy().astype(float)
    prof = pd.Series(vol, index=mins).groupby(level=0).mean()
    if len(hist_prof) >= 20:
        base = pd.concat(hist_prof[-20:], axis=1).mean(axis=1).reindex(mins).to_numpy()
        ratio = vol / np.where(base > 0, base, np.nan)
        thr = np.nanpercentile(np.concatenate(hist_ratios[-40:]), 100 * 2 / 3) if len(hist_ratios) >= 40 else np.nan
        ph, pl = rd.h[D0], rd.l[D0]; tol = .10 * (ph - pl); lowrange = prng[D0] <= prng.iloc[max(0, k - 21):k - 1].quantile(1 / 3) if k > 21 else False
        hi, lo, cl, idx = w.high.to_numpy(), w.low.to_numpy(), w.close.to_numpy(), w.index
        doneH = doneL = False
        if np.isfinite(thr):
            for i in range(len(w) - 15):
                if not (ratio[i] > thr): continue
                if (idx[i + 15] - idx[i]).seconds != 900: continue
                dirn = 0
                if not doneH and ph - tol <= hi[i] < ph: dirn = 1; doneH = True
                elif not doneL and pl < lo[i] <= pl + tol: dirn = -1; doneL = True
                if dirn: trades.append(dict(day=pd.Timestamp(D1), t=idx[i], dir=dirn, net=dirn * (cl[i + 15] - cl[i]) - 2.0, lowrange=bool(lowrange)))
        hist_ratios.append(ratio[np.isfinite(ratio)])
    hist_prof.append(prof)
T = pd.DataFrame(trades); T['blk'] = T.day.dt.year.map(lambda y: 'DEV' if y <= 2022 else ('VAL' if y <= 2025 else 'F26'))
for lab, m in [('E1 all overnight sessions', T.net == T.net), ('E2 low prior-range days', T.lowrange)]:
    print(lab)
    for b, g in T[m].groupby('blk'): print(f'   {b}: n={len(g):4d} net={g.net.mean():+6.2f} gross={g.net.mean() + 2:+6.2f} win={(g.net > 0).mean():.2f} p={stats.ttest_1samp(g.net, 0).pvalue:.3f}')
print('by ET hour (E1, gross):', {h: round(g.net.mean() + 2, 1) for h, g in T.groupby(T.t.dt.hour)})
T.to_csv('reports/caa2_overnight_trades.csv', index=False)
