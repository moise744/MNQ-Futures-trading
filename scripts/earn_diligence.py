"""EARN diligence (v22.523): MNQ continuation after AAPL/AMZN/GOOGL/META/MSFT after-hours earnings. Frozen rule:
R = close 16:10 - close 15:59 on a day with an 8-K Item 2.02 accepted 16:00-16:35 ET by one of the 5 names;
trade sign(R) from close 16:10 to close 16:54; cost 1.5 pt. This script characterises it (no new rule is adopted here):
grid of reaction-end x exit, |R| dose-response, entry delay, cost sensitivity, long/short, per ticker, per year,
MAE/MFE path, stops, liquidity (MNQ 1-min volume 16:10-16:54 on these days), bootstrap CI."""
import sys; sys.path.insert(0, '.')
import numpy as np, pandas as pd
from scipy import stats
from scripts.wsgta_method_backtest import load
d = load(); M = pd.concat([d['old'], d['new']]); M = M[~M.index.duplicated()].sort_index()
F = pd.read_csv('data/sec_earnings_8k/megacap_8k_item202_2020_2026.csv'); F['t'] = pd.to_datetime(F.accepted_utc).dt.tz_convert('America/New_York')
F = F[F.ticker.isin(['AAPL', 'AMZN', 'GOOGL', 'META', 'MSFT']) & (F.t.dt.hour == 16) & (F.t.dt.minute <= 35)]
F['day'] = F.t.dt.date; days = F.groupby('day').ticker.apply(lambda x: '+'.join(sorted(set(x))))
rows = []
for day, tk in days.items():
    D0 = pd.Timestamp(day).tz_localize('America/New_York')
    w = M.loc[D0 + pd.Timedelta('15:59:00'): D0 + pd.Timedelta('16:59:00')]
    if len(w) < 30: continue
    c = w.close; get = lambda hm, c=c, D0=D0: c.get(D0 + pd.Timedelta(hm + ':00'))
    base = get('15:59'); rows.append(dict(day=pd.Timestamp(day), tk=tk, w=w, base=base, get=get))
def trade(r, rend, exit_, delay=0, cost=1.5):
    b, e0 = r['base'], r['get'](rend)
    t0 = (pd.Timestamp('2000-01-01 ' + rend) + pd.Timedelta(minutes=delay)).strftime('%H:%M'); e_in, e_out = r['get'](t0), r['get'](exit_)
    if None in (b, e0, e_in, e_out) or e0 == b: return np.nan
    return np.sign(e0 - b) * (e_out - e_in) - cost
def summ(x):
    x = pd.Series(x).dropna(); return f'n={len(x):3d} net={x.mean():+6.1f} med={x.median():+6.1f} win={(x > 0).mean():.2f} p={stats.ttest_1samp(x, 0).pvalue:.3f}'
print('== grid (reaction end x exit), net pts/trade, all 2020-26')
for rend in ['16:05', '16:10', '16:14']:
    print(rend, ' | '.join(f'{ex}: {np.nanmean([trade(r, rend, ex) for r in rows]):+5.1f}' for ex in ['16:30', '16:45', '16:54', '16:59']))
base = pd.DataFrame([dict(day=r['day'], tk=r['tk'], R=(r['get']('16:10') or np.nan) - r['base'], net=trade(r, '16:10', '16:54')) for r in rows]).dropna()
print('\n== frozen rule', summ(base.net))
bs = [base.net.sample(len(base), replace=True).mean() for _ in range(5000)]; print('bootstrap 95% CI of mean:', np.round(np.percentile(bs, [2.5, 97.5]), 1))
base['absR'] = base.R.abs(); base['q'] = pd.qcut(base.absR, 3, labels=['small', 'mid', 'large'])
print('\n== |R| dose-response'); [print(' ', q, summ(g.net), f'|R| range {g.absR.min():.0f}-{g.absR.max():.0f}') for q, g in base.groupby('q', observed=True)]
print('\n== entry delay'); [print(f'  +{dl} min', summ([trade(r, '16:10', '16:54', dl) for r in rows])) for dl in [0, 1, 2, 5]]
print('\n== cost'); [print(f'  cost {c}', summ([trade(r, '16:10', '16:54', 0, c) for r in rows])) for c in [1.0, 1.5, 2.5, 4.0]]
print('\n== direction'); [print('  long' if s > 0 else '  short', summ(g.net)) for s, g in base.groupby(np.sign(base.R))]
print('\n== per ticker (days with that ticker)')
for tk in ['AAPL', 'AMZN', 'GOOGL', 'META', 'MSFT']: print(f'  {tk:5s}', summ(base[base.tk.str.contains(tk)].net))
print('\n== per year'); [print(' ', y, summ(g.net)) for y, g in base.groupby(base.day.dt.year)]
# MAE / MFE and stops
path = []
for r in rows:
    b, e0 = r['base'], r['get']('16:10')
    if None in (b, e0) or e0 == b: continue
    s = np.sign(e0 - b); w = r['w'].loc[r['w'].index > r['day'].tz_localize('America/New_York') + pd.Timedelta('16:10:00')]
    w = w.loc[w.index <= r['day'].tz_localize('America/New_York') + pd.Timedelta('16:54:00')]
    if len(w) == 0: continue
    fav = s * (w.high - e0) if s > 0 else s * (w.low - e0); adv = s * (w.low - e0) if s > 0 else s * (w.high - e0)
    path.append(dict(day=r['day'], s=s, e0=e0, R=abs(e0 - b), mfe=fav.max(), mae=adv.min(), w=w, vol=w.volume.sum(), vmin=w.volume.median()))
P = pd.DataFrame(path)
print('\n== MAE/MFE (pts): MAE median', round(P.mae.median(), 1), 'p90', round(P.mae.quantile(.1), 1), '| MFE median', round(P.mfe.median(), 1), 'p90', round(P.mfe.quantile(.9), 1))
def stop_run(k=None, fixed=None):
    out = []
    for r in P.itertuples():
        stop = -(k * r.R) if k else -fixed; res = None
        for t, row in r.w.iterrows():
            adv = r.s * ((row.low if r.s > 0 else row.high) - r.e0)
            if adv <= stop: res = stop; break
        if res is None: res = r.s * (r.w.close.iloc[-1] - r.e0)
        out.append(res - 1.5)
    return out
print('== stops'); print('  none   ', summ(stop_run(fixed=1e9)))
for k in [1, 2]: print(f'  {k}x|R| ', summ(stop_run(k=k)))
for fx in [20, 40, 60]: print(f'  {fx} pts ', summ(stop_run(fixed=fx)))
print('\n== liquidity: MNQ contracts traded 16:10-16:54 on these days: median total', int(P.vol.median()), ', median per minute', int(P.vmin.median()), ', min total', int(P.vol.min()))
base.to_csv('reports/earn_trades_2020_2026.csv', index=False)
