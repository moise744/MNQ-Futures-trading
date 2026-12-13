"""Cross-market 1-minute shocks -> MNQ scalp (v22.520). Pre-registered before any result. No MBO.
Series X: XAUUSD, USDJPY, EURUSD (Dukascopy 1-min BID, owned corpus; broker quotes). MNQ: rth_days cache.
Per RTH day (09:30-15:59 ET), using the PRIOR 5 sessions: sdX, sdN = std of 1-min log returns; beta = OLS slope of MNQ
1-min returns on X 1-min returns. Minute t in 09:45-15:30: zX = rX_t/sdX, zN = rN_t/sdN.
  (a) |zX| > 4                 -> trade MNQ in sign(beta*rX_t), close t -> close t+5
  (b) |zX| > 4 and |zN| < 1    -> same (MNQ has not yet reacted)
Non-overlapping per test; cost 1.5; net tested vs 0. DEV 2020-22 / VAL 2023-25 / 2026. Survival: net>0 & p<.05 in both
DEV and VAL. Holm over 6 on pooled net p."""
import pickle
import numpy as np, pandas as pd
from scipy import stats
P = 'xauusd-dukascopy-downloader/data/processed/'
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
def series(sym):
    x = pd.concat([pd.read_parquet(f'{P}{sym}_m1_{y}.parquet') for y in range(2020, 2027)])
    x = x[x.volume > 0].set_index('timestamp').close; x.index = pd.to_datetime(x.index, utc=True).tz_convert('America/New_York')
    return x[~x.index.duplicated()].sort_index()
rows = []
for sym in ['xauusd', 'usdjpy', 'eurusd']:
    X = series(sym); hist = []; prev = None
    for d in sorted(D):
        g = D[d]
        if len(g) < 380: continue
        x = pd.DataFrame({'n': g.close}).join(X.rename('x'), how='inner')
        if len(x) < 330: continue
        ln, lx = np.log(x.n.to_numpy()), np.log(x.x.to_numpy()); idx = x.index; n = x.n.to_numpy()
        cont = np.array([(idx[i] - idx[i - 1]).seconds == 60 for i in range(1, len(idx))])
        rN, rX = np.diff(ln), np.diff(lx)
        ok = prev is None or abs(n[0] / prev - 1) <= .015; prev = n[-1]
        if len(hist) >= 5 and ok:
            HN = np.concatenate([h[0] for h in hist[-5:]]); HX = np.concatenate([h[1] for h in hist[-5:]])
            sdN, sdX = HN.std(), HX.std(); beta = np.polyfit(HX, HN, 1)[0]
            free = {'a': -1, 'b': -1}
            for i in range(1, len(n) - 5):
                t = idx[i].time()
                if t < pd.Timestamp('09:45').time() or t > pd.Timestamp('15:30').time() or not cont[i - 1]: continue
                if (idx[i + 5] - idx[i]).seconds != 300: continue
                zX, zN = rX[i - 1] / sdX, rN[i - 1] / sdN
                if abs(zX) <= 4: continue
                s = np.sign(beta * rX[i - 1]); val = s * (n[i + 5] - n[i])
                for k, cond in [('a', True), ('b', abs(zN) < 1)]:
                    if cond and i > free[k] and s != 0:
                        rows.append(dict(test=f'{sym.upper()} ({k})', day=pd.Timestamp(d), g=val, beta=beta)); free[k] = i + 5
        m = np.r_[False, cont] if False else None
        hist.append((rN[cont], rX[cont]))
T = pd.DataFrame(rows); T['blk'] = T.day.dt.year.map(lambda y: 'DEV' if y <= 2022 else ('VAL' if y <= 2025 else 'F26'))
out = []
for name, g in T.groupby('test'):
    r = {'test': name}
    for b in ['DEV', 'VAL', 'F26']:
        x = g[g.blk == b].g - 1.5; r[f'{b}_n'] = len(x); r[f'{b}_gross'] = x.mean() + 1.5; r[f'{b}_net'] = x.mean()
        r[f'{b}_pnet'] = stats.ttest_1samp(x, 0).pvalue if len(x) > 2 else np.nan
    r['pool_pnet'] = stats.ttest_1samp(g[g.blk != 'F26'].g - 1.5, 0).pvalue
    r['SURVIVES'] = bool(r['DEV_net'] > 0 and r['VAL_net'] > 0 and r['DEV_pnet'] < .05 and r['VAL_pnet'] < .05); out.append(r)
O = pd.DataFrame(out); run = 0; O['holm'] = np.nan
for k, i in enumerate(O.pool_pnet.sort_values().index): run = max(run, min(1, (len(O) - k) * O.pool_pnet[i])); O.loc[i, 'holm'] = run
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30); print(O.round(3).to_string(index=False))
T.to_csv('reports/crossmarket_shock_scalps_trades.csv', index=False)
