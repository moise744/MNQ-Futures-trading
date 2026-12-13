"""FINRA short-volume ratio -> next MNQ session, per reports/PREREG_FINRA_SHORT_VOLUME_STATE_V23_25.md.
Discovery MNQ 2020-2025 only (2026 FINRA files not fetched; S2 sealed). State first-known the evening of FINRA date d -> used for session d+1."""
import pickle
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
NY = 'America/New_York'
F = pd.read_csv('data/finra_short_volume/cnms_selected.csv', sep='|', header=None,
                names=['Date', 'Symbol', 'ShortVolume', 'ShortExemptVolume', 'TotalVolume', 'Market'], dtype={'Date': str})
F = F[F.Date.str.fullmatch(r'\d{8}')].drop_duplicates(['Date', 'Symbol'])
F['Date'] = pd.to_datetime(F.Date)
for c in ('ShortVolume', 'TotalVolume'): F[c] = pd.to_numeric(F[c], errors='coerce')
q = F[F.Symbol == 'QQQ'].set_index('Date').sort_index(); q = q.ShortVolume / q.TotalVolume
a = F[F.Symbol != 'QQQ'].groupby('Date')[['ShortVolume', 'TotalVolume']].sum(); a = a.ShortVolume / a.TotalVolume
def z(s): return (s - s.shift(1).rolling(60, min_periods=50).mean()) / s.shift(1).rolling(60, min_periods=50).std()
S = pd.DataFrame({'qqq': z(q), 'agg': z(a)}).dropna()
print('FINRA days', len(S), S.index.min().date(), S.index.max().date())
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
keys = sorted(k for k in D if pd.Timestamp('2020-01-01').date() <= k < pd.Timestamp('2026-01-01').date())
rows = []
for i in range(1, len(keys)):
    d0, d1 = keys[i - 1], keys[i]
    st = S[S.index <= pd.Timestamp(d0)]
    if not len(st) or st.index[-1] != pd.Timestamp(d0): continue      # require the FINRA file for the prior session itself
    g0, g1 = D[d0], D[d1]
    c10 = g1.close.get(pd.Timestamp(f'{d1} 10:00', tz=NY)); c1559 = g1.close.get(pd.Timestamp(f'{d1} 15:59', tz=NY))
    if c10 is None or c1559 is None: continue
    rows.append(dict(day=pd.Timestamp(d1), qqq=st.qqq.iloc[-1], agg=st['agg'].iloc[-1],
                     w0=g1.open.iloc[0] - g0.close.iloc[-1], w1=c1559 - g1.open.iloc[0], w2=c1559 - c10))
X = pd.DataFrame(rows); X['half'] = np.where(X.day.dt.year <= 2022, 'H1', 'H2')
print('sessions', len(X))
ps, labs = [], []
for st in ('qqq', 'agg'):
    for w in ('w0', 'w1', 'w2'):
        r = stats.spearmanr(X[st], X[w]); ps.append(r.pvalue); labs.append(f'{st}->{w}')
        print(f'{st} -> {w}: rho {r.correlation:+.3f} p {r.pvalue:.3f} | halves', {h: round(stats.spearmanr(g[st], g[w]).correlation, 3) for h, g in X.groupby('half')},
              '| years', {y: round(stats.spearmanr(g[st], g[w]).correlation, 2) for y, g in X.groupby(X.day.dt.year)})
print('Holm:', dict(zip(labs, np.round(multipletests(ps, method='holm')[1], 3))))
for st in ('qqq', 'agg'):
    for w in ('w1', 'w2'):
        sgn = np.sign(stats.spearmanr(X[X.half == 'H1'][st], X[X.half == 'H1'][w]).correlation)   # sign from the first half ONLY
        net = sgn * np.sign(X[st]) * X[w] - 1.5
        print(f'trade {st}/{w} (sign {sgn:+.0f} from H1): net H1 {net[X.half == "H1"].mean():+.2f} | H2 {net[X.half == "H2"].mean():+.2f} (p {stats.ttest_1samp(net[X.half == "H2"], 0).pvalue:.3f})')
X['t'] = pd.qcut(X.qqq, 5, labels=False)
print('QQQ z quintile mean W1 pts by half:\n', X.groupby(['t', 'half']).w1.mean().round(1).unstack())
X.to_csv('reports/finra_short_volume_sessions.csv', index=False)
