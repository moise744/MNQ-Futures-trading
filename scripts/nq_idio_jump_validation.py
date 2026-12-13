"""Validation of the FROZEN NQ idiosyncratic 1-minute jump continuation rule (v22.517; freeze note
reports/NQ_IDIO_JUMP_CONTINUATION_FREEZE_V22_517.md, written before validation data was examined).
P1: |z_1min| > 3 -> MNQ in sign(z), entry close t, exit close t+5, cost 1.5, no overlap, minutes 09:45-15:30.
S1: P1 & prior-day FRED VIX > 20.  Execution check: entry close t+1, exit t+6.
Pass (P1): 2023-01-01..2026-05-29 mean net > 0, p < .05, and positive in >= 2 of 2023/2024/2025."""
import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
COST = 1.5
rows = []
for f in sorted(glob.glob('data/dukascopy_index/USA500IDXUSD/*.pkl')): rows += pickle.load(open(f, 'rb'))
S = pd.DataFrame(rows, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index()
S.index = pd.to_datetime(S.index, utc=True).tz_convert('America/New_York'); S = S[~S.index.duplicated()]; S = S[S.v > 0].c
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
v = pd.read_csv('data/external_macro/fred_vixcls.csv', parse_dates=['observation_date']); v['VIXCLS'] = pd.to_numeric(v.VIXCLS, errors='coerce'); v = v.dropna().set_index('observation_date').VIXCLS
hist = []; prev_close = None; T = []
for d in sorted(D):
    g = D[d]
    if len(g) < 380: continue
    x = pd.DataFrame({'nq': g.close}).join(S.rename('sp'), how='inner')
    if len(x) < 360: continue
    ln, ls = np.log(x.nq.to_numpy()), np.log(x.sp.to_numpy()); idx = x.index; nq = x.nq.to_numpy()
    gap_ok = prev_close is None or abs(nq[0] / prev_close - 1) <= .015; prev_close = nq[-1]
    rn, rs = np.diff(ln), np.diff(ls)
    if len(hist) >= 5 and gap_ok:
        HN = np.concatenate([h[0] for h in hist[-5:]]); HS = np.concatenate([h[1] for h in hist[-5:]])
        beta = np.polyfit(HS, HN, 1)[0]; sd = (HN - beta * HS).std()
        vx = v[v.index < pd.Timestamp(d)]; vix = vx.iloc[-1] if len(vx) else np.nan
        free = -1
        for i in range(1, len(ln) - 6):
            if i <= free: continue
            tt = idx[i].time()
            if tt < pd.Timestamp('09:45').time() or tt > pd.Timestamp('15:30').time(): continue
            if (idx[i] - idx[i - 1]).seconds != 60 or (idx[i + 6] - idx[i]).seconds != 360: continue
            z = ((ln[i] - ln[i - 1]) - beta * (ls[i] - ls[i - 1])) / sd
            if abs(z) > 3:
                s = np.sign(z)
                T.append(dict(day=pd.Timestamp(d), z=z, vix=vix, net=s * (nq[i + 5] - nq[i]) - COST, net_delay=s * (nq[i + 6] - nq[i + 1]) - COST))
                free = i + 5
    hist.append((rn, rs))
T = pd.DataFrame(T); T.to_csv('reports/nq_idio_jump_trades.csv', index=False)
T['blk'] = np.where(T.day < '2022-10-01', 'DEV(seen)', np.where(T.day < '2023-01-01', 'gap 2022Q4', 'VALIDATION'))
def show(x, lab, col='net'):
    y = x[col]; print(f'{lab:40s} n={len(y):5d} net={y.mean():+6.2f} win={(y > 0).mean():.3f} p={stats.ttest_1samp(y, 0).pvalue if len(y) > 2 else np.nan:.4f}')
for b, g in T.groupby('blk'):
    show(g, f'P1 {b}'); show(g[g.vix > 20], f'S1 (VIX>20) {b}'); show(g, f'P1 {b} ENTRY DELAYED 1 MIN', 'net_delay')
V = T[T.blk == 'VALIDATION']
for y, g in V.groupby(V.day.dt.year): show(g, f'  P1 validation {y}')
yrs = V.groupby(V.day.dt.year).net.mean(); pos = (yrs[[y for y in [2023, 2024, 2025] if y in yrs.index]] > 0).sum()
p = stats.ttest_1samp(V.net, 0).pvalue
print('PASS' if (V.net.mean() > 0 and p < .05 and pos >= 2) else 'FAIL', f'(mean {V.net.mean():+.2f}, p {p:.4f}, positive years {pos}/3)')
