"""Entry-timing study on capitulation-flag days (v22.514). Flag days = D2N entry days U NDC2 entry days (known before the
open). Long, exit 15:59 close, no stop, cost 1.5 pt. Pre-registered entries (before any result):
 E0 10:00 bar close (registered baseline)   E1 09:31 close   E2 10:30 close
 E3 limit buy at the session VWAP (first minute 10:00-11:59 whose low <= VWAP of the prior minute; fill at that VWAP), else 12:00 close
 E4 limit buy at 10:00 close - 0.25*ATR20 (daily RTH range mean, prior 20 sessions) by 11:59, else 12:00 close
 E5 limit buy at the 09:30-09:59 low by 11:59, else 12:00 close
Adoption rule (as the v22.486 exit study): beat E0's total in BOTH DEV 2020-22 and VAL 2023-25, and max drawdown not worse."""
import pickle
import numpy as np, pandas as pd
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); days = sorted(D)
flag = set(pd.read_csv('reports/ndc2_trade_log_2020_2026.csv', parse_dates=['nd']).nd.dt.date) | \
       set(pd.to_datetime(pd.read_csv('reports/mbo_d2n_trade_log_full_2020_2026.csv').entry_date).dt.date)
rows = []; ranges = []
for d in days:
    g = D[d]
    if d in flag and len(g) >= 390 and len(ranges) >= 20:
        o, h, l, c, v = (g[k].to_numpy() for k in ['open', 'high', 'low', 'close', 'volume'])
        atr = np.mean(ranges[-20:]); tp = (h + l + c) / 3; vw = np.cumsum(tp * np.maximum(v, 1)) / np.cumsum(np.maximum(v, 1))
        ex = c[389]; e = {'E0 10:00': c[29], 'E1 09:31': c[0], 'E2 10:30': c[59]}
        def limit(level_fn):
            for i in range(30, 150):
                L = level_fn(i)
                if l[i] <= L: return min(o[i], L)
            return c[149]
        e['E3 VWAP limit'] = limit(lambda i: vw[i - 1]); e['E4 dip .25ATR'] = limit(lambda i: c[29] - .25 * atr)
        e['E5 OR30 low'] = limit(lambda i: l[:30].min())
        for k, px in e.items(): rows.append(dict(day=pd.Timestamp(d), entry=k, net=ex - px - 1.5))
    ranges.append(g.high.max() - g.low.min())
T = pd.DataFrame(rows); T['blk'] = T.day.dt.year.map(lambda y: 'DEV' if y <= 2022 else ('VAL' if y <= 2025 else 'F26'))
def mdd(x): cs = x.cumsum(); return (cs - cs.cummax()).min()
S = T.groupby(['entry', 'blk']).net.agg(n='size', mean='mean', total='sum', win=lambda x: (x > 0).mean(), mdd=mdd).unstack('blk')
print(S.round(1).to_string())
base = S.xs('E0 10:00')
for k in S.index:
    ok = all(S.loc[k, ('total', b)] > base[('total', b)] and S.loc[k, ('mdd', b)] >= base[('mdd', b)] for b in ['DEV', 'VAL'])
    print(f'{k:15s} adopt={ok}')
T.to_csv('reports/capitulation_entry_timing_trades.csv', index=False)
