"""BTC 1-min shocks -> MNQ, per reports/PREREG_BTC_MINUTE_SHOCK_V23_39.md (MNQ 2020-2025)."""
import json, os, pickle, sys, time, urllib.request
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
NY = 'America/New_York'
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
keys = sorted(k for k in D if pd.Timestamp('2020-01-01').date() <= k < pd.Timestamp('2026-01-01').date())
F = 'data/btc_binance/btcusdt_1m_rth_2020_2025.pkl'
if not os.path.exists(F):
    out = {}
    for i, k in enumerate(keys):
        s = int(pd.Timestamp(f'{k} 09:29', tz=NY).tz_convert('UTC').timestamp() * 1000)
        for a in range(5):
            try: js = json.loads(urllib.request.urlopen(f'https://api.binance.com/api/v3/klines?symbol=BTCUSDT&interval=1m&startTime={s}&limit=392', timeout=60).read()); break
            except Exception: time.sleep(3 * (a + 1))
        else: continue
        out[k] = pd.Series([float(r[4]) for r in js], index=pd.to_datetime([r[0] for r in js], unit='ms', utc=True).tz_convert(NY))
        if i % 200 == 0: print('fetched', i, k, flush=True)
    pickle.dump(out, open(F, 'wb'))
B = pickle.load(open(F, 'rb'))
def run(th):
    ev = []
    for k in keys:
        if k not in B: continue
        g = D[k]; b = B[k]; m = g.close
        j = pd.concat([m.rename('m'), b.rename('b')], axis=1).dropna()
        if len(j) < 300: continue
        rb = np.log(j.b).diff(); rm = np.log(j.m).diff()
        zb = rb / rb.shift(1).rolling(60, min_periods=40).std(); zm = rm / rm.shift(1).rolling(60, min_periods=40).std()
        last = -99; c = j.m.to_numpy()
        for i in range(len(j) - 16):
            if i - last < 15 or not np.isfinite(zb.iloc[i]) or not np.isfinite(zm.iloc[i]): continue
            if abs(zb.iloc[i]) >= th and abs(zm.iloc[i]) < 1:
                s = np.sign(zb.iloc[i]); ev.append(dict(day=pd.Timestamp(k), r5=s * (c[i + 5] - c[i]) - 1.5, r15=s * (c[i + 15] - c[i]) - 1.5)); last = i
    return pd.DataFrame(ev)
E = run(4); E['half'] = np.where(E.day.dt.year <= 2022, 'H1', 'H2')
print('events |z|>=4:', len(E))
ps = []
for col in ('r5', 'r15'):
    p = stats.ttest_1samp(E[col], 0).pvalue; ps.append(p)
    print(f'{col}: net {E[col].mean():+.2f} pt (p {p:.3f}, win {(E[col] > 0).mean():.2f}) | halves', {h: round(g[col].mean(), 2) for h, g in E.groupby('half')},
          '| years', {y: round(g[col].mean(), 2) for y, g in E.groupby(E.day.dt.year)}, '| gross', round(E[col].mean() + 1.5, 2))
print('Holm:', np.round(multipletests(ps, method='holm')[1], 3))
for th in (3, 5):
    e = run(th); print(f'threshold {th}: n {len(e)}, r5 net {e.r5.mean():+.2f}, gross {e.r5.mean() + 1.5:+.2f}')
