"""v24.31 MF-2 per reports/PREREG_MF2_OVERNIGHT_RANGE_FADE_V24_31.md. Discovery 2020-22; validation 2023-25 only if discovery passes; 2026 sealed."""
import pickle, sys
import numpy as np, pandas as pd
from scipy import stats

TICK, COST = 0.25, 2.0
X = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))['old']


def night_trades(g, B, mode='fade', tmax=60):
    o, h, l, c, v = (g[k].values.astype(float) for k in ('open', 'high', 'low', 'close', 'volume'))
    tp = (h + l + c) / 3; cv = np.cumsum(v); vw = np.where(cv > 0, np.cumsum(tp * v) / np.maximum(cv, 1e-9), tp)
    mins = np.array([(t.hour * 60 + t.minute - 20 * 60) % 1440 for t in g.index])        # minutes since 20:00
    out = []; i = int(np.searchsorted(mins, 30)); n = len(c)
    while i < n - 1 and mins[i] <= 330:
        dev = c[i] - vw[i]
        if abs(dev) >= B:
            s = -np.sign(dev) if mode == 'fade' else np.sign(dev); e = o[i + 1]; stop = e - s * B; tgt_d = abs(e - vw[i]); x = None; j = i + 1
            while j < n and j <= i + tmax and mins[j] < 360:
                if (s > 0 and l[j] <= stop) or (s < 0 and h[j] >= stop): x = stop if (s > 0 and o[j] > stop) or (s < 0 and o[j] < stop) else o[j]; break
                tgt = vw[j - 1] if mode == 'fade' else e + s * tgt_d                         # mirror: same distance, the other way
                if (s > 0 and h[j] >= tgt + TICK and tgt > e) or (s < 0 and l[j] <= tgt - TICK and tgt < e): x = tgt; break
                j += 1
            if x is None: j = min(j, n - 1); x = c[j]
            out.append(dict(R=(s * (x - e) - COST) / B, late=mins[i] >= 300)); i = j + 1; continue
        i += 1
    return out


# boundary: flat night, one pop of 2B above VWAP that falls back -> one fade at the next open, exit at VWAP
idx = pd.date_range('2021-03-02 20:00', '2021-03-03 01:59', freq='1min', tz='America/New_York')
g = pd.DataFrame(dict(open=100.0, high=100.1, low=99.9, close=100.0, volume=100.0), index=idx)
g.iloc[60, :4] = [100, 102.2, 100, 102.0]; g.iloc[61, :4] = [101.9, 102.0, 99.0, 99.2]
r = night_trades(g, B=1.0)
vw = ((g.high + g.low + g.close) / 3 * g.volume).iloc[:61].sum() / g.volume.iloc[:61].sum()
assert len(r) == 1 and abs(r[0]['R'] - ((101.9 - vw) - COST)) < 1e-9, r
print(f'boundary OK: one fade, net {r[0]["R"]:+.3f}R (entry 101.9, VWAP {vw:.4f}, cost {COST})')

# nights
X = X[X.index.year <= 2022] if '--validate' not in sys.argv else X[(X.index.year >= 2022) & (X.index.year <= 2025)]
nights = {}
for d in pd.date_range(X.index[0].date(), X.index[-1].date(), freq='D'):
    if d.dayofweek > 3: continue
    a = pd.Timestamp(f'{d.date()} 20:00', tz='America/New_York'); b = a + pd.Timedelta(hours=6)
    g = X[(X.index >= a) & (X.index < b)]
    if len(g) < 300: continue
    if (g.close.pct_change().abs() > 0.01).any(): continue
    nights[d] = g
keys = sorted(nights); rng = pd.Series({d: nights[d].high.max() - nights[d].low.min() for d in keys})
Bs = rng.shift(1).rolling(20, min_periods=20).median() * 0.25
rows = []
for d in keys:
    if np.isnan(Bs[d]) or Bs[d] <= 0: continue
    for mode in ('fade', 'mirror'):
        for t in night_trades(nights[d], Bs[d], mode): rows.append(dict(day=d, mode=mode, **t))
Z = pd.DataFrame(rows)
if '--validate' in sys.argv: Z = Z[Z.day.dt.year >= 2023]
F, M = Z[Z['mode'] == 'fade'], Z[Z['mode'] == 'mirror']
ns = F.groupby('day').R.sum(); tt = stats.ttest_1samp(ns, 0); p = tt.pvalue / 2 if tt.statistic > 0 else 1 - tt.pvalue / 2
yrs = F.groupby(F.day.dt.year).R.mean().round(3).to_dict()
print(f"\n{'VALIDATION 2023-25' if '--validate' in sys.argv else 'DISCOVERY 2020-22'}: {F.day.nunique()} nights, {len(F)} fades ({len(F) / F.day.nunique():.1f}/night), median band {Bs.median():.1f} pt")
print(f"  fade   per trade {F.R.mean():+.3f}R, win {(F.R > 0).mean():.0%}, per night {ns.mean():+.3f}R, one-sided p {p:.3f}; by year {yrs}")
print(f"  mirror per trade {M.R.mean():+.3f}R")
print(f"  fade 20:30-00:59 {F[~F.late].R.mean():+.3f}R (n {int((~F.late).sum())}) vs 01:00-01:30 {F[F.late].R.mean():+.3f}R (n {int(F.late.sum())})")
ok = F.R.mean() > 0 and p < .05 and F.R.mean() > M.R.mean() and sum(v > 0 for v in yrs.values()) >= 2
print('PASS' if ok else 'FAIL', '(validation runs only after a discovery pass)' if '--validate' not in sys.argv else '')
