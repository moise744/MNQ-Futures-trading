"""BTC weekend move -> MNQ Monday, per reports/PREREG_BTC_WEEKEND_MNQ_V23_29.md. Discovery 2020-2025; 2026 not fetched."""
import json, os, sys, time, urllib.request
import numpy as np, pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
sys.path.insert(0, '.')
NY = 'America/New_York'
F = 'data/btc_binance/btcusdt_1h_2019_2025.csv'
if not os.path.exists(F):
    os.makedirs('data/btc_binance', exist_ok=True); rows = []
    t = int(pd.Timestamp('2019-12-01', tz='UTC').timestamp() * 1000); end = int(pd.Timestamp('2026-01-01', tz='UTC').timestamp() * 1000)
    while t < end:
        js = json.loads(urllib.request.urlopen(f'https://api.binance.com/api/v3/klines?symbol=BTCUSDT&interval=1h&startTime={t}&limit=1000', timeout=60).read())
        if not js: break
        rows += [(r[0], float(r[4])) for r in js if r[0] < end]; t = js[-1][0] + 3600_000; time.sleep(.2)
    pd.DataFrame(rows, columns=['open_ms', 'close']).to_csv(F, index=False)
B = pd.read_csv(F); B['ts'] = pd.to_datetime(B.open_ms + 3600_000, unit='ms', utc=True).dt.tz_convert(NY)   # bar END time
B = B.set_index('ts').close
print('BTC hours', len(B), B.index.min(), B.index.max())
from scripts.wsgta_method_backtest import load
d = load(); M = d['old']; M = M[~M.index.duplicated()].sort_index()   # 2020-2025 only; sealed 2026 bars never touched
M.index = M.index.tz_convert(NY) if M.index.tz is not None else M.index.tz_localize('UTC').tz_convert(NY)
M = M[(M.index >= '2019-12-01') & (M.index < '2026-01-01')]
rows = []; rolls = 0
for fri in pd.date_range('2020-01-03', '2025-12-26', freq='W-FRI'):
    sun = fri + pd.Timedelta(days=2); mon = fri + pd.Timedelta(days=3)
    f17 = pd.Timestamp(f'{fri.date()} 17:00', tz=NY); s18 = pd.Timestamp(f'{sun.date()} 18:00', tz=NY)
    fb = M[(M.index < f17) & (M.index >= f17 - pd.Timedelta(hours=1))]
    sb = M[(M.index >= s18) & (M.index < s18 + pd.Timedelta(hours=1))]
    mr = M[(M.index >= pd.Timestamp(f'{mon.date()} 09:30', tz=NY)) & (M.index <= pd.Timestamp(f'{mon.date()} 15:59', tz=NY))]
    pre = M[(M.index <= pd.Timestamp(f'{mon.date()} 09:29', tz=NY)) & (M.index > s18)]
    if len(fb) == 0 or len(sb) == 0 or len(mr) < 380 or len(pre) == 0: continue    # holiday / missing
    fc, so = fb.close.iloc[-1], sb.open.iloc[0]
    if abs(so / fc - 1) > .03: rolls += 1; continue
    b0 = B.get(f17); b1 = B.get(s18)
    if b0 is None or b1 is None: continue
    rows.append(dict(mon=mon, btc=np.log(b1 / b0), gap=so / fc - 1, MON=mr.close.iloc[-1] - mr.open.iloc[0], SUNNIGHT=pre.close.iloc[-1] - so))
X = pd.DataFrame(rows); X['half'] = np.where(X.mon.dt.year <= 2022, 'H1', 'H2')
print(f'weekends {len(X)} (excluded >3% gap: {rolls})')
r = stats.spearmanr(X.btc, X.gap); print(f'B1 premise BTC_wk vs MNQ gap: rho {r.correlation:+.3f} p {r.pvalue:.4f}')
ps = []
r2 = stats.spearmanr(X.btc, X.MON); ps.append(r2.pvalue)
print(f'B2 BTC_wk -> MON RTH: rho {r2.correlation:+.3f} p {r2.pvalue:.3f} | halves', {h: round(stats.spearmanr(g.btc, g.MON).correlation, 3) for h, g in X.groupby('half')},
      '| years', {y: round(stats.spearmanr(g.btc, g.MON).correlation, 2) for y, g in X.groupby(X.mon.dt.year)})
Z = X[['btc', 'gap']]; Z = (Z - Z.mean()) / Z.std()
m = sm.OLS(X.MON, sm.add_constant(Z)).fit(cov_type='HAC', cov_kwds={'maxlags': 2}); ps.append(m.pvalues.btc)
print(f'B3 MON ~ BTC_wk + GAP: btc {m.params.btc:+.2f}/SD (p {m.pvalues.btc:.3f}), gap {m.params.gap:+.2f}/SD (p {m.pvalues.gap:.3f})')
r4 = stats.spearmanr(X.btc, X.SUNNIGHT); ps.append(r4.pvalue)
print(f'B4 BTC_wk -> Sun night (Sun 18:00->Mon 09:29): rho {r4.correlation:+.3f} p {r4.pvalue:.3f} | halves', {h: round(stats.spearmanr(g.btc, g.SUNNIGHT).correlation, 3) for h, g in X.groupby('half')})
print('Holm:', np.round(multipletests(ps, method='holm')[1], 3))
sgn = np.sign(stats.spearmanr(X[X.half == 'H1'].btc, X[X.half == 'H1'].MON).correlation)
net = sgn * np.sign(X.btc) * X.MON - 1.5
print(f'trade (sign {sgn:+.0f} from H1): net H1 {net[X.half == "H1"].mean():+.1f} | H2 {net[X.half == "H2"].mean():+.1f} (p {stats.ttest_1samp(net[X.half == "H2"], 0).pvalue:.3f})')
X.to_csv('reports/btc_weekend_mnq.csv', index=False)
