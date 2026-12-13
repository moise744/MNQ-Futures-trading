"""Scalps inside MNQ's overnight session at foreign-market opens (v22.516). Pre-registered before any result.
Opens (converted with real time zones, so DST differences are handled): Tokyo 09:00 Asia/Tokyo, Shanghai 09:30
Asia/Shanghai, Frankfurt 09:00 Europe/Berlin, London 08:00 Europe/London. For each open T (a weekday session, MNQ 24h bars):
  (a) ORB15: first 1-min close outside the T..T+14 range between T+15 and T+120 -> continuation, hold 60 min
  (b) DRIVE: sign(close T+14 - close T-1) -> continuation T+14 -> T+74
  (c) FAILED ORB15: break as (a), then a close back inside within 15 min -> fade, hold 60 min
One test per row on the traded direction's signed gross; the mirror is not a second test. Cost 2.0 pt (thin overnight
book). DEV 2020-22 / VAL 2023-25 / fresh 2026. Survival as before; Holm over 12. Skip sessions with any missing minute
in the needed window."""
import sys; sys.path.insert(0, '.')
import numpy as np, pandas as pd
from scipy import stats
from scripts.wsgta_method_backtest import load
COST = 2.0
d = load(); M = pd.concat([d['old'], d['new']]); M = M[~M.index.duplicated()].sort_index()
OPENS = {'Tokyo': ('Asia/Tokyo', '09:00'), 'Shanghai': ('Asia/Shanghai', '09:30'), 'Frankfurt': ('Europe/Berlin', '09:00'), 'London': ('Europe/London', '08:00')}
dates = pd.date_range('2020-01-06', '2026-05-29', freq='B')
rows = []
for name, (tz, hm) in OPENS.items():
    for day in dates:
        T = pd.Timestamp(f'{day.date()} {hm}', tz=tz).tz_convert('America/New_York')
        w = M.loc[T - pd.Timedelta(minutes=1): T + pd.Timedelta(minutes=135)]
        if len(w) < 130: continue
        idx = {t: i for i, t in enumerate(w.index)}
        def at(m): return idx.get(T + pd.Timedelta(minutes=m))
        need = [at(m) for m in (-1, 14, 74)]
        if None in need: continue
        o, h, l, c = w.open.to_numpy(), w.high.to_numpy(), w.low.to_numpy(), w.close.to_numpy()
        i0, i14 = at(0), at(14)
        if i0 is None: continue
        H, L = h[i0:i14 + 1].max(), l[i0:i14 + 1].min()
        dr = np.sign(c[i14] - c[at(-1)])
        if dr != 0: rows.append(dict(test=f'{name} DRIVE', day=day, val=dr * (c[at(74)] - c[i14])))
        brk = None
        for i in range(i14 + 1, min(at(120) or len(c) - 1, len(c) - 61)):
            if c[i] > H: brk = (i, 1); break
            if c[i] < L: brk = (i, -1); break
        if brk:
            i, s = brk; rows.append(dict(test=f'{name} ORB15 break', day=day, val=s * (c[i + 60] - c[i])))
            for j in range(i + 1, min(i + 16, len(c) - 61)):
                if L <= c[j] <= H: rows.append(dict(test=f'{name} ORB15 failed (fade)', day=day, val=-s * (c[j + 60] - c[j]))); break
X = pd.DataFrame(rows); X['blk'] = X.day.dt.year.map(lambda y: 'DEV' if y <= 2022 else ('VAL' if y <= 2025 else 'F26'))
out = []
for name, g in X.groupby('test'):
    r = {'test': name}
    for b in ['DEV', 'VAL', 'F26']:
        v = g[g.blk == b].val; r[f'{b}_n'] = len(v); r[f'{b}_gross'] = v.mean(); r[f'{b}_p'] = stats.ttest_1samp(v, 0).pvalue if len(v) > 2 else np.nan
    pool = g[g.blk != 'F26'].val; side = np.sign(pool.mean()); r['side'] = 'as-rule' if side > 0 else 'mirror'
    for b in ['DEV', 'VAL', 'F26']: r[f'{b}_net'] = (side * g[g.blk == b].val).mean() - COST
    r['pool_p'] = stats.ttest_1samp(pool, 0).pvalue
    r['SURVIVES'] = bool(np.sign(r['DEV_gross']) == np.sign(r['VAL_gross']) and r['DEV_p'] < .05 and r['VAL_p'] < .05 and r['DEV_net'] > 0 and r['VAL_net'] > 0)
    out.append(r)
O = pd.DataFrame(out); run = 0; O['holm'] = np.nan
for k, i in enumerate(O.pool_p.sort_values().index): run = max(run, min(1, (len(O) - k) * O.pool_p[i])); O.loc[i, 'holm'] = run
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30); print(O.round(3).to_string(index=False))
X.to_csv('reports/overnight_open_scalps_trades.csv', index=False)
