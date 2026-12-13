"""Midday-state -> afternoon screen (v22.527). Pre-registered before any result. MNQ RTH cache, FRED VIX, cost 1.5.
At 11:59 (all inputs causal; ATR = mean prior-20 RTH ranges; VWAP from 09:30), trade 11:59 close -> 15:59 close:
 M1 strong morning trend: |close11:59-open|/ATR in the top tercile (causal expanding) -> sign(morning move)
 M2 wide morning: morning range/ATR top tercile -> sign(morning move)
 M3 close11:59 in top 10% of the morning range -> LONG      M4 bottom 10% -> SHORT
 M5 close11:59 > VWAP + 0.3 ATR -> LONG                     M6 < VWAP - 0.3 ATR -> SHORT
 M7 opening gap (|open - prior close| > 0.3 ATR) not filled by 11:59 -> gap direction
 M8 first hour and 10:30-11:59 moves have opposite signs -> sign(10:30-11:59 move)
PRIMARY universe = prior-day VIX <= 20 (calm days, where HVM does not trade); also all days (reported).
Unit = session; DEV 2020-22 / VAL 2023-25 / 2026; survival: net > 0, p < .05 (net) in both blocks; Holm over the 8
primary tests. The mirror direction is implied (a significantly negative net = the fade works; reported as such)."""
import pickle
import numpy as np, pandas as pd
from scipy import stats
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
v = pd.read_csv('data/external_macro/fred_vixcls.csv', parse_dates=['observation_date']); v['x'] = pd.to_numeric(v.VIXCLS, errors='coerce'); v = v.dropna().set_index('observation_date').x
rows = []; ranges = []; prev = None
for d in sorted(D):
    g = D[d]
    if len(g) < 390: prev = g; ranges.append(g.high.max() - g.low.min()); continue
    o, h, l, c, vol = (g[k].to_numpy() for k in ['open', 'high', 'low', 'close', 'volume'])
    vx = v[v.index < pd.Timestamp(d)]
    if len(ranges) >= 20 and prev is not None and len(vx) and abs(o[0] / prev.close.iloc[-1] - 1) <= .015:
        atr = np.mean(ranges[-20:]); pc = prev.close.iloc[-1]; mh, ml = h[:150].max(), l[:150].min()
        tp = (h + l + c) / 3; vw = np.cumsum(tp[:150] * np.maximum(vol[:150], 1))[-1] / np.cumsum(np.maximum(vol[:150], 1))[-1]
        gap = o[0] - pc; filled = (l[:150].min() <= pc) if gap > 0 else (h[:150].max() >= pc)
        rows.append(dict(day=pd.Timestamp(d), vix=vx.iloc[-1], atr=atr, mv=c[149] - o[0], rng=(mh - ml) / atr, pos=(c[149] - ml) / max(mh - ml, 1e-9),
                         dv=(c[149] - vw) / atr, gap=gap / atr, filled=filled, h1=c[59] - o[0], h2=c[149] - c[59], aft=c[389] - c[149]))
    prev = g; ranges.append(g.high.max() - g.low.min())
X = pd.DataFrame(rows)
for col in ['mvabs', 'rng']:
    s = X.mv.abs() / X.atr if col == 'mvabs' else X.rng
    X[col + '_hi'] = s > s.expanding(250).quantile(2 / 3).shift(1)
X.loc[X.index < 250, ['mvabs_hi', 'rng_hi']] = False
sig = {'M1 strong morning trend': np.where(X.mvabs_hi, np.sign(X.mv), 0), 'M2 wide morning range': np.where(X.rng_hi, np.sign(X.mv), 0),
       'M3 at morning high -> long': np.where(X.pos > .9, 1, 0), 'M4 at morning low -> short': np.where(X.pos < .1, -1, 0),
       'M5 above VWAP+.3ATR -> long': np.where(X.dv > .3, 1, 0), 'M6 below VWAP-.3ATR -> short': np.where(X.dv < -.3, -1, 0),
       'M7 unfilled gap -> gap dir': np.where((X.gap.abs() > .3) & (~X.filled), np.sign(X.gap), 0),
       'M8 morning reversal -> late-morning dir': np.where(np.sign(X.h1) * np.sign(X.h2) < 0, np.sign(X.h2), 0)}
X['blk'] = X.day.dt.year.map(lambda y: 'DEV' if y <= 2022 else ('VAL' if y <= 2025 else 'F26'))
out = []
for uni, mask in [('CALM (VIX<=20)', X.vix <= 20), ('ALL days', X.vix > -1)]:
    for name, s in sig.items():
        m = mask & (s != 0); net = (s * X.aft - 1.5)[m]; b = X.blk[m]; r = {'universe': uni, 'test': name}
        for bb in ['DEV', 'VAL', 'F26']:
            x = net[b == bb]; r[f'{bb}_n'] = len(x); r[f'{bb}_net'] = x.mean(); r[f'{bb}_p'] = stats.ttest_1samp(x, 0).pvalue if len(x) > 2 else np.nan
        r['pool_p'] = stats.ttest_1samp(net[b != 'F26'], 0).pvalue
        r['SURVIVES'] = bool(r['DEV_net'] > 0 and r['VAL_net'] > 0 and r['DEV_p'] < .05 and r['VAL_p'] < .05)
        r['FADE_WORKS'] = bool(r['DEV_net'] < -3 and r['VAL_net'] < -3 and r['DEV_p'] < .05 and r['VAL_p'] < .05)
        out.append(r)
O = pd.DataFrame(out); prim = O.universe.str.startswith('CALM'); ps = O.loc[prim, 'pool_p']; run = 0; O['holm'] = np.nan
for k, i in enumerate(ps.sort_values().index): run = max(run, min(1, (len(ps) - k) * ps[i])); O.loc[i, 'holm'] = run
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30); print(O.round(3).to_string(index=False))
