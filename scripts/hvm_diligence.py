"""HVM diligence (v22.523): prior-day FRED VIX close > 20 -> trade sign(close 11:59 - open 09:30) from close 11:59 to
close 15:59, cost 1.5. Characterisation only: grid (VIX threshold x signal end), morning-move size dose-response, entry
delay, cost, long/short, excluding capitulation days, per year, MAE/MFE, stops (ATR-based), monthly P&L, drawdown,
correlation with D2N/NDC2/CAA1f/Monday-RTH daily P&L where logs exist."""
import pickle
import numpy as np, pandas as pd
from scipy import stats
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
v = pd.read_csv('data/external_macro/fred_vixcls.csv', parse_dates=['observation_date']); v['x'] = pd.to_numeric(v.VIXCLS, errors='coerce'); v = v.dropna().set_index('observation_date').x
flag = set(pd.read_csv('reports/ndc2_trade_log_2020_2026.csv', parse_dates=['nd']).nd.dt.date) | set(pd.to_datetime(pd.read_csv('reports/mbo_d2n_trade_log_full_2020_2026.csv').entry_date).dt.date)
rows = []; ranges = []; prev = None
for d in sorted(D):
    g = D[d]
    if len(g) < 390: prev = g; ranges.append(g.high.max() - g.low.min()); continue
    o, h, l, c = (g[k].to_numpy() for k in ['open', 'high', 'low', 'close'])
    vx = v[v.index < pd.Timestamp(d)]
    if len(ranges) >= 20 and len(vx) and (prev is None or abs(o[0] / prev.close.iloc[-1] - 1) <= .015):
        rows.append(dict(day=pd.Timestamp(d), vix=vx.iloc[-1], atr=np.mean(ranges[-20:]), o=o, h=h, l=l, c=c, cap=d in flag))
    prev = g; ranges.append(g.high.max() - g.low.min())
def tr(r, send=149, delay=0, cost=1.5):
    s = np.sign(r['c'][send] - r['o'][0]); return np.nan if s == 0 else s * (r['c'][389] - r['c'][send + delay]) - cost
def summ(x):
    x = pd.Series(x).dropna(); return f'n={len(x):4d} net={x.mean():+6.1f} med={x.median():+6.1f} win={(x > 0).mean():.2f} p={stats.ttest_1samp(x, 0).pvalue:.3f}'
print('== grid: VIX threshold x signal end (net pts/trade)')
ends = {'11:00': 89, '11:30': 119, '12:00': 149, '12:30': 179}
for th in [18, 20, 22, 25]:
    print(f' VIX>{th}: ' + ' | '.join(f'{k}: {np.nanmean([tr(r, e) for r in rows if r["vix"] > th]):+5.1f}' for k, e in ends.items()))
H = [r for r in rows if r['vix'] > 20]; B = pd.DataFrame([dict(day=r['day'], net=tr(r), mv=(r['c'][149] - r['o'][0]) / r['atr'], cap=r['cap'], vix=r['vix']) for r in H]).dropna()
print('\n== frozen rule', summ(B.net)); bs = [B.net.sample(len(B), replace=True).mean() for _ in range(5000)]; print('bootstrap 95% CI', np.round(np.percentile(bs, [2.5, 97.5]), 1))
B['q'] = pd.qcut(B.mv.abs(), 3, labels=['small', 'mid', 'large']); print('\n== morning move size (|move|/ATR)'); [print(' ', q, summ(g.net)) for q, g in B.groupby('q', observed=True)]
print('\n== entry delay'); [print(f'  +{dl} min', summ([tr(r, 149, dl) for r in H])) for dl in [0, 1, 5, 15]]
print('\n== cost'); [print(f'  {c}', summ([tr(r, 149, 0, c) for r in H])) for c in [1.5, 3.0, 5.0]]
print('\n== direction'); [print('  long' if s > 0 else '  short', summ(g.net)) for s, g in B.groupby(np.sign(B.mv))]
print('\n== capitulation overlap'); print('  excluding D2N/NDC2 days', summ(B[~B.cap].net)); print('  only those days       ', summ(B[B.cap].net))
print('\n== per year'); [print(' ', y, summ(g.net)) for y, g in B.groupby(B.day.dt.year)]
# MAE/MFE & stops
P = []
for r in H:
    s = np.sign(r['c'][149] - r['o'][0])
    if s == 0: continue
    e = r['c'][149]; hh, ll = r['h'][150:390], r['l'][150:390]
    adv = (ll - e) if s > 0 else (e - hh); fav = (hh - e) if s > 0 else (e - ll)
    P.append(dict(s=s, e=e, atr=r['atr'], mae=adv.min(), mfe=fav.max(), hh=hh, ll=ll, cl=r['c'][389]))
P = pd.DataFrame(P); print('\n== MAE median', round(P.mae.median(), 1), 'p10', round(P.mae.quantile(.1), 1), '| MFE median', round(P.mfe.median(), 1), '| ATR median', round(P.atr.median(), 1))
def stops(k):
    out = []
    for r in P.itertuples():
        st = k * r.atr; res = None
        for hi, lo in zip(r.hh, r.ll):
            if (r.s > 0 and lo <= r.e - st) or (r.s < 0 and hi >= r.e + st): res = -st; break
        out.append((r.s * (r.cl - r.e) if res is None else res) - 1.5)
    return out
print('== stops (k x daily ATR20)'); print('  none', summ(stops(1e9))); [print(f'  {k} ATR', summ(stops(k))) for k in [.25, .5, 1.0]]
m = B.set_index('day').net.resample('M').sum(); m = m[m != 0]
cs = B.set_index('day').net.cumsum(); print('\n== months with trades', len(m), 'losing', (m < 0).sum(), '| worst month', round(m.min(), 1), 'pts | max drawdown', round((cs - cs.cummax()).min(), 1), 'pts | trades/yr', round(len(B) / 6.4, 1))
B.to_csv('reports/hvm_trades_2020_2026.csv', index=False)
