"""v24.30 MF-1 per reports/PREREG_MF1_QUIET_OPEN_RANGE_FADE_V24_30.md. 2026 is computed only if discovery AND validation pass."""
import pickle, sys
import numpy as np, pandas as pd
from scipy import stats

TICK, COST = 0.25, 1.5
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
days = [k for k in sorted(D) if len(D[k]) == 390]


def fade_day(g, B, start=30, last_entry=329, flat=385, tmax=60):
    o, h, l, c, v = (g[k].values.astype(float) for k in ('open', 'high', 'low', 'close', 'volume'))
    tp = (h + l + c) / 3; cv = np.cumsum(v); vw = np.where(cv > 0, np.cumsum(tp * v) / np.maximum(cv, 1e-9), tp)
    out = []; i = start
    while i <= last_entry:
        dev = c[i] - vw[i]
        if abs(dev) >= B and i + 1 < 390:
            s = -np.sign(dev); e = o[i + 1]; stop = e - s * B; x = None; j = i + 1
            while j <= min(i + tmax, flat):
                if (s > 0 and l[j] <= stop) or (s < 0 and h[j] >= stop): x = stop if (s > 0 and o[j] > stop) or (s < 0 and o[j] < stop) else o[j]; break
                tgt = vw[j - 1]
                if (s > 0 and h[j] >= tgt + TICK and tgt > e) or (s < 0 and l[j] <= tgt - TICK and tgt < e): x = tgt; break
                j += 1
            if x is None: j = min(i + tmax, flat); x = c[j]
            out.append((s * (x - e) - COST) / B); i = j + 1; continue
        i += 1
    return out


# boundary: hand-built day, price pops 2B above a flat VWAP then returns -> one winning fade
g = pd.DataFrame(dict(open=100.0, high=100.1, low=99.9, close=100.0, volume=1000.0), index=range(390))
g.loc[40, ['open', 'high', 'low', 'close']] = [100, 102.2, 100, 102.0]; g.loc[41, ['open', 'high', 'low', 'close']] = [101.9, 102.0, 99.0, 99.2]
r = fade_day(g, B=1.0)
vw40 = ((g.high + g.low + g.close) / 3 * g.volume).iloc[:41].sum() / g.volume.iloc[:41].sum()
assert len(r) == 1 and abs(r[0] - ((101.9 - vw40) - COST) / 1.0) < 1e-9, (r, vw40)
print(f'boundary OK: one fade, entry 101.9, exit at VWAP {vw40:.4f}, net {r[0]:+.3f}R')

ms = []; adr = []; o0 = []
for k in days:
    g = D[k]; ms.append(abs(g.close.iloc[4] / g.open.iloc[0] - 1)); adr.append((g.high.max() - g.low.min()) / g.open.iloc[0] * 1e4); o0.append(g.open.iloc[0])
ms = pd.Series(ms); q1 = ms.shift(1).rolling(250, min_periods=120).quantile(1 / 3); q2 = ms.shift(1).rolling(250, min_periods=120).quantile(2 / 3)
A = pd.Series(adr).shift(1).rolling(20, min_periods=20).median()
rows = []
for n, k in enumerate(days):
    if k.year >= 2026 or np.isnan(q1[n]) or np.isnan(A[n]): continue
    tier = 'LOW' if ms[n] < q1[n] else ('TOP' if ms[n] > q2[n] else 'MID')
    B = 0.15 * A[n] / 1e4 * o0[n]
    for rr in fade_day(D[k], B): rows.append(dict(day=pd.Timestamp(k), tier=tier, R=rr))
X = pd.DataFrame(rows); X['set'] = np.where(X.day.dt.year <= 2022, 'discovery 2020-22', 'validation 2023-25')
res = {}
for st, g in X.groupby('set'):
    print(f'\n{st}: {len(g)} trades on {g.day.nunique()} days ({len(g) / g.day.nunique():.1f}/day)')
    for t in ('LOW', 'MID', 'TOP'):
        gg = g[g.tier == t]; ds = gg.groupby('day').R.sum(); tt = stats.ttest_1samp(ds, 0); p = tt.pvalue / 2 if tt.statistic > 0 else 1 - tt.pvalue / 2
        print(f"  {t}: {len(gg)} trades / {gg.day.nunique()} days | per trade {gg.R.mean():+.3f}R | win {(gg.R > 0).mean():.0%} | per day {ds.mean():+.3f}R (one-sided p {p:.3f}) | by year {gg.groupby(gg.day.dt.year).R.mean().round(3).to_dict()}")
        res[(st, t)] = (gg.R.mean(), p)
    print(f"  all days: per trade {g.R.mean():+.3f}R")
dpass = res[('discovery 2020-22', 'LOW')][0] > 0 and res[('discovery 2020-22', 'LOW')][1] < .05 and res[('discovery 2020-22', 'LOW')][0] > res[('discovery 2020-22', 'TOP')][0]
vpass = res[('validation 2023-25', 'LOW')][0] > 0 and res[('validation 2023-25', 'LOW')][1] < .05 and res[('validation 2023-25', 'LOW')][0] > res[('validation 2023-25', 'TOP')][0]
print(f'\nDISCOVERY PASS {dpass} | VALIDATION PASS {vpass}' + ('' if dpass and vpass else ' -> 2026 not opened'))
