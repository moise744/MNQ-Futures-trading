"""FSV robustness on a broader NDX basket, per reports/PREREG_FSV_BROAD_BASKET_V23_32.md (MNQ 2020-2025)."""
import pickle
import numpy as np, pandas as pd
from scipy import stats
NY = 'America/New_York'
ORIG = ['AAPL', 'MSFT', 'NVDA', 'AMZN', 'GOOGL', 'META', 'AVGO', 'TSLA', 'COST']
NEW = ['NFLX', 'ADBE', 'PEP', 'CSCO', 'AMD', 'INTC', 'QCOM', 'TXN', 'AMGN', 'INTU', 'HON', 'AMAT', 'SBUX', 'ISRG', 'GILD', 'MU']
F = pd.read_csv('data/finra_short_volume/cnms_wide.csv', sep='|', header=None, names=['Date', 'Symbol', 'S', 'SE', 'T', 'Mkt'], dtype={'Date': str})
F = F[F.Date.str.fullmatch(r'\d{8}')].drop_duplicates(['Date', 'Symbol']); F['Date'] = pd.to_datetime(F.Date)
for c in ('S', 'T'): F[c] = pd.to_numeric(F[c], errors='coerce')
print('FINRA days', F.Date.nunique(), F.Date.min().date(), F.Date.max().date(), '| symbols', F.Symbol.nunique())
def agg(names):
    g = F[F.Symbol.isin(names)].groupby('Date')[['S', 'T']].sum(); s = g['S'] / g['T']
    return (s - s.shift(1).rolling(60, min_periods=50).mean()) / s.shift(1).rolling(60, min_periods=50).std()
Z = pd.DataFrame({'agg9': agg(ORIG), 'agg16': agg(NEW), 'agg25': agg(ORIG + NEW)}).dropna()
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
keys = sorted(k for k in D if pd.Timestamp('2020-01-01').date() <= k < pd.Timestamp('2026-01-01').date())
rows = []
for i in range(1, len(keys)):
    d0, d1 = pd.Timestamp(keys[i - 1]), keys[i]
    if d0 not in Z.index: continue
    g0, g1 = D[keys[i - 1]], D[d1]
    rows.append(dict(day=pd.Timestamp(d1), **Z.loc[d0].to_dict(), w0=g1.open.iloc[0] - g0.close.iloc[-1], w1=g1.close.iloc[-1] - g1.open.iloc[0]))
X = pd.DataFrame(rows); X['half'] = np.where(X.day.dt.year <= 2022, 'H1', 'H2')
print('sessions', len(X), '| corr agg9 vs agg16:', round(X.agg9.corr(X.agg16), 3))
for s in ('agg9', 'agg16', 'agg25'):
    for w in ('w0', 'w1'):
        r = stats.spearmanr(X[s], X[w])
        print(f'{s} -> {w}: rho {r.correlation:+.3f} p {r.pvalue:.3f} | halves', {h: round(stats.spearmanr(g[s], g[w]).correlation, 3) for h, g in X.groupby('half')},
              '| years', {y: round(stats.spearmanr(g[s], g[w]).correlation, 2) for y, g in X.groupby(X.day.dt.year)})
ok = all(stats.spearmanr(g.agg16, g.w0).correlation < 0 and stats.spearmanr(g.agg16, g.w1).correlation > 0 for _, g in X.groupby('half'))
print('ROBUSTNESS (AGG16: W0<0 and W1>0 in both halves):', 'PASS' if ok else 'FAIL')
