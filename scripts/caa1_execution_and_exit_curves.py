"""CAA1 CONTROL (frozen signal, 459 trades) -- execution-delay curve and exit-time curve (v22.534). Pre-registered.
1-minute bars only (no MBO), so sub-minute delays are BOUNDED by proxies (disclosed):
  0s  = signal-bar close (registered);  ~1-15s = open of bar t+1;  ~30s = midpoint (h+l)/2 of bar t+1,
  ~30s worst = adverse extreme of bar t+1 (high for a long, low for a short);  60/120/180/300s = close of bar t+1/2/3/5.
Exit = close 15 bars after the (delayed) entry bar. Costs: base 1.5 pt round turn; slippage scenarios +0.5 / +1.0 pt
extra per round turn. For each: mean net, p(net), DEV/VAL, profitable months (2020-25), worst month, max DD ($, 1 MNQ).
Exit curve (entry = signal close): hold 5, 10, 15, 20, 30, 45, 60 minutes, same metrics; the registered 15 min is the
control -- no hold is adopted unless it beats 15 in BOTH blocks on mean AND profitable-month share (v22.486 precedent)."""
import pickle, numpy as np, pandas as pd
from scipy import stats
C = pd.read_csv('reports/mnq_caa1_filtered_trade_log_2020_2025.csv', parse_dates=['trade_date'])
C['ts'] = pd.to_datetime(C.entry_ts, utc=True).dt.tz_convert('America/New_York'); C = C.sort_values('ts').reset_index(drop=True)
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
rows = []
for r in C.itertuples():
    g = D.get(r.ts.date())
    if g is None or r.ts not in g.index: continue
    i = g.index.get_loc(r.ts); o, h, l, c = (g[k].to_numpy() for k in ['open', 'high', 'low', 'close']); s = 1 if r.direction == 'LONG' else -1
    if i + 5 + 60 >= len(c): continue
    ent = {'0s': (c[i], i), '~1-15s': (o[i + 1], i + 1), '~30s mid': ((h[i + 1] + l[i + 1]) / 2, i + 1),
           '~30s worst': ((h[i + 1] if s > 0 else l[i + 1]), i + 1), '60s': (c[i + 1], i + 1), '120s': (c[i + 2], i + 2), '180s': (c[i + 3], i + 3), '300s': (c[i + 5], i + 5)}
    row = dict(day=r.trade_date, blk='DEV' if r.trade_date.year <= 2022 else 'VAL', ctrl=r.net_pnl_pts)
    for k, (px, j) in ent.items():
        exit_i = j + 15 if k != '0s' else i + 15
        row[k] = s * (c[exit_i] - px)
    for hold in [5, 10, 15, 20, 30, 45, 60]: row[f'H{hold}'] = s * (c[i + hold] - c[i])
    rows.append(row)
T = pd.DataFrame(rows); print('trades evaluated', len(T), '| control check: mean registered net', round(T.ctrl.mean(), 2), 'vs recomputed 0s net', round((T['0s'] - 1.5).mean(), 2))
def stat(x):
    m = x.groupby(T.day.dt.to_period('M')).sum(); cs = x.groupby(T.day).sum().cumsum()
    return f"net {x.mean():+5.2f} p {stats.ttest_1samp(x, 0).pvalue:.3f} | DEV {x[T.blk == 'DEV'].mean():+5.2f} VAL {x[T.blk == 'VAL'].mean():+5.2f} | months+ {(m > 0).mean():.0%} worst ${m.min() * 2:,.0f} | maxDD ${(cs - cs.cummax()).min() * 2:,.0f}"
print('\n== EXECUTION DELAY (exit 15 min after entry)')
for k in ['0s', '~1-15s', '~30s mid', '~30s worst', '60s', '120s', '180s', '300s']:
    for extra in [0, .5, 1.0]:
        print(f'  {k:11s} cost {1.5 + extra:.1f}: ' + stat(T[k] - 1.5 - extra))
print('\n== EXIT / HOLD TIME (entry at signal close, cost 1.5)')
for hold in [5, 10, 15, 20, 30, 45, 60]: print(f'  hold {hold:2d} min: ' + stat(T[f'H{hold}'] - 1.5))
T.to_csv('reports/caa1_execution_exit_curves.csv', index=False)
