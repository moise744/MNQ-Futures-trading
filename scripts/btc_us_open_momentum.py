"""v23.115 Part B per reports/PREREG_EXIT_METHODS_SMALL_ACCOUNT_V23_115.md: BTC US-open momentum (Binance perp 1m as spot proxy).
Usage: python scripts/btc_us_open_momentum.py [VAL]   (validation 2023-25 only if development passes)."""
import pickle, sys
import numpy as np, pandas as pd
from scipy import stats
VAL = len(sys.argv) > 1 and sys.argv[1] == 'VAL'
X = pickle.load(open('data/btc_binance/btcusdt_perp_1m_2020_2025.pkl', 'rb'))
X.index = pd.DatetimeIndex(pd.to_datetime(X.ms.values, unit='ms', utc=True)).tz_convert('America/New_York'); X = X[~X.index.duplicated()].sort_index()
idx, O, C = X.index, X.open.values, X.close.values
def at(day, hhmm, kind):
    ts = pd.Timestamp(f'{day} {hhmm}', tz='America/New_York')
    if kind == 'close':
        i = idx.searchsorted(ts, side='right') - 1; return C[i] if i >= 0 and ts - idx[i] <= pd.Timedelta(minutes=2) else np.nan
    i = idx.searchsorted(ts, side='left'); return O[i] if i < len(idx) and idx[i] - ts <= pd.Timedelta(minutes=2) else np.nan
rows = []
for d in pd.date_range('2020-01-02', '2025-12-31'):
    d = d.date(); v = [at(d, '09:30', 'open'), at(d, '09:34', 'close'), at(d, '09:35', 'open'), at(d, '15:59', 'close')]
    if np.isnan(v).any(): continue
    rows.append(dict(day=pd.Timestamp(d), M=(v[1] / v[0] - 1) * 1e4, fwd=(v[3] / v[2] - 1) * 1e4))
T = pd.DataFrame(rows)
print('boundary check', T.iloc[0].to_dict(), '| days', len(T))
cut = T.M.abs().shift(1).rolling(250, min_periods=120).quantile(2 / 3)
Xt = T[T.M.abs() > cut].copy(); Xt['gross'] = np.sign(Xt.M) * Xt.fwd; Xt['net'] = Xt.gross - 22.0
per = (Xt.day.dt.year >= 2023) if VAL else (Xt.day.dt.year <= 2022)
D = Xt[per]; Tp = T[(T.day.dt.year >= 2023) if VAL else (T.day.dt.year <= 2022)]
t_ = stats.ttest_1samp(D.net, 0); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
rho = stats.spearmanr(Tp.M, Tp.fwd)[0]
print(f"{'VALIDATION 2023-25' if VAL else 'DEVELOPMENT 2020-22'}: trades {len(D)} gross {D.gross.mean():+.2f} bp net {D.net.mean():+.2f} bp (cost 22) win {(D.net > 0).mean():.0%} one-sided p {p1:.3f} rho {rho:+.3f}")
print('by year net', D.groupby(D.day.dt.year).net.mean().round(1).to_dict(), '| gross', D.groupby(D.day.dt.year).gross.mean().round(1).to_dict())
print('PASS' if (D.net.mean() > 0 and p1 < (0.05 if VAL else 0.10)) else 'FAIL')
