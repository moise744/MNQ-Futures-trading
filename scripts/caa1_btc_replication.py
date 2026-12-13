"""CAA1 mechanism replication on Binance BTCUSDT perpetual (1m, 24/7), per reports/PREREG_CAA1_BTC_REPLICATION_V23_54.md."""
import json, os, sys, time, urllib.request
sys.path.insert(0, '.')
import numpy as np, pandas as pd
from scipy import stats
import engine.live_signals as LS
F = 'data/btc_binance/btcusdt_perp_1m_2020_2025.pkl'
if not os.path.exists(F):   # resumable: Binance public monthly archives (data.binance.vision), same klines as the API
    import io, zipfile
    D = 'data/btc_binance/perp_1m'; os.makedirs(D, exist_ok=True); parts = []
    for m in pd.period_range('2020-01', '2025-12', freq='M'):
        fz = f'{D}/BTCUSDT-1m-{m}.zip'
        if not os.path.exists(fz):
            for a in range(6):
                try:
                    blob = urllib.request.urlopen(f'https://data.binance.vision/data/futures/um/monthly/klines/BTCUSDT/1m/BTCUSDT-1m-{m}.zip', timeout=120).read()
                    open(fz, 'wb').write(blob); break
                except Exception: time.sleep(5 * (a + 1))
            else:
                print('skip missing month', m, flush=True); continue
        z = zipfile.ZipFile(fz); raw = z.open(z.namelist()[0]).read().decode()
        df = pd.read_csv(io.StringIO(raw), header=None)
        if not str(df.iloc[0, 0]).isdigit(): df = df.iloc[1:]
        df = df.iloc[:, :6].astype(float); df.columns = ['ms', 'open', 'high', 'low', 'close', 'volume']; df['ms'] = df.ms.astype('int64')
        parts.append(df); print('month', m, len(df), flush=True)
    pd.concat(parts).to_pickle(F)
B = pd.read_pickle(F); B.index = pd.to_datetime(B.ms, unit='ms', utc=True); B = B[~B.index.duplicated()].sort_index()
print('BTC bars', len(B), B.index.min(), B.index.max())
B['trade_date'] = B.index.date
hi = B.groupby('trade_date').high.max(); lo = B.groupby('trade_date').low.min(); ds = sorted(hi.index)
PH = {ds[i]: hi[ds[i - 1]] for i in range(1, len(ds))}; PL = {ds[i]: lo[ds[i - 1]] for i in range(1, len(ds))}
B['vol_ratio'] = B.volume / B.volume.rolling(20 * 1440, min_periods=1440).mean().shift(1)
vth = B.vol_ratio.rolling(40 * 1440, min_periods=40 * 1440).quantile(2 / 3).shift(1)
c = B.close.to_numpy(); td = B.trade_date.to_numpy(); idx = B.index; COST = 6.0
def run(shift):
    r = B[['high', 'low', 'close', 'trade_date', 'vol_ratio']].copy(); rg = {d: PH[d] - PL[d] for d in PH}
    r['prior_day_high'] = r.trade_date.map(lambda d: PH.get(d, np.nan) + shift * rg.get(d, np.nan))
    r['prior_day_low'] = r.trade_date.map(lambda d: PL.get(d, np.nan) + shift * rg.get(d, np.nan))
    ev = LS.find_absorption_tests_causal(r, vth); ev = ev[ev.test_dir != 0]
    out = []
    for i in np.flatnonzero(B.index.isin(ev.index)):
        if i + 15 < len(c) and td[i + 15] == td[i]:
            s = int(ev.test_dir.iloc[np.searchsorted(ev.index, idx[i])]); out.append((idx[i], s, s * (c[i + 15] / c[i] - 1) * 1e4))
    D = pd.DataFrame(out, columns=['ts', 'dir', 'gross_bp']); D = D[D.ts >= '2020-01-01']; D['net_bp'] = D.gross_bp - COST; return D
out = []
def Pr(s=''): out.append(s); print(s)
Pr('# CAA1 mechanism on BTCUSDT perpetual (1m, 24/7, UTC days; cost 6 bp round trip)\n')
Pr('| Levels | n | Gross bp | Net bp | p (net>0) | 2020-22 gross | 2023-25 gross | win (gross) |'); Pr('|---|---|---|---|---|---|---|---|')
R = {}
for s in (0.0, -0.5, -0.25, 0.25, 0.5):
    D = run(s); R[s] = D; h1, h2 = D[D.ts.dt.year <= 2022].gross_bp.mean(), D[D.ts.dt.year >= 2023].gross_bp.mean()
    Pr(f'| {"REAL" if s == 0 else f"shifted {s:+.2f}"} | {len(D)} | {D.gross_bp.mean():+.2f} | {D.net_bp.mean():+.2f} | {stats.ttest_1samp(D.net_bp, 0, alternative="greater").pvalue:.3f} | {h1:+.2f} | {h2:+.2f} | {(D.gross_bp > 0).mean():.0%} |')
Rr = R[0.0]; h = lambda D, a, b: D[(D.ts.dt.year >= a) & (D.ts.dt.year <= b)].gross_bp.mean()
b2 = all(Rr.gross_bp.mean() > R[s].gross_bp.mean() and h(Rr, 2020, 2022) > h(R[s], 2020, 2022) and h(Rr, 2023, 2025) > h(R[s], 2023, 2025) for s in (-0.5, -0.25, 0.25, 0.5))
b1 = Rr.net_bp.mean() > 0 and stats.ttest_1samp(Rr.net_bp, 0, alternative='greater').pvalue < .05 and h(Rr, 2020, 2022) - COST > 0 and h(Rr, 2023, 2025) - COST > 0
Pr(f'\nB2 mechanism (REAL beats every placebo in both halves) and REAL gross > 0: {b2 and Rr.gross_bp.mean() > 0} | B1 economic (net > 0, p < .05, both halves): {b1}')
Pr('REAL by year (gross bp): ' + ', '.join(f'{y} {g.gross_bp.mean():+.1f} (n{len(g)})' for y, g in Rr.groupby(Rr.ts.dt.year)))
Pr('REAL by side: ' + ', '.join(f'{"LONG" if k > 0 else "SHORT"} {g.gross_bp.mean():+.2f} (n{len(g)})' for k, g in Rr.groupby('dir')))
open('reports/CAA1_BTC_REPLICATION_RESULTS.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
