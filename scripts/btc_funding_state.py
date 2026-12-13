"""v23.117 per reports/PREREG_BTC_FUNDING_STATE_V23_117.md: BTC perp funding (crowded leverage) -> next MNQ RTH session."""
import pickle
import numpy as np, pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
NY = 'America/New_York'

F = pd.read_csv('data/btc_funding/btcusdt_funding_2019_2025.csv')
F = pd.Series(F.rate.values, index=pd.to_datetime(F.ts, format='mixed', utc=True)).sort_index()
BTC = pickle.load(open('data/btc_binance/btcusdt_perp_1m_2020_2025.pkl', 'rb'))
BTC.index = pd.DatetimeIndex(pd.to_datetime(BTC.ms.values, unit='ms', utc=True))
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
rows = []
for k in sorted(k for k in D if 2020 <= k.year <= 2025):
    g = D[k]
    if len(g) < 380: continue
    t_open = pd.Timestamp(f'{k} 09:30', tz=NY).tz_convert('UTC')
    f3 = F[F.index < t_open].iloc[-3:]                                   # three settlements before the open (PIT)
    if len(f3) < 3 or (t_open - f3.index[0]) > pd.Timedelta(hours=26): continue
    b1 = BTC.close.asof(t_open - pd.Timedelta(minutes=1)); b0 = BTC.close.asof(t_open - pd.Timedelta(hours=24, minutes=1))
    rows.append(dict(day=pd.Timestamp(k), F=f3.mean(), last_ts=f3.index[-1], op=g.open.iloc[0], rth=g.close.iloc[-1] - g.open.iloc[0],
                     btc24=(b1 / b0 - 1) * 1e4))
S = pd.DataFrame(rows)
S['prev_rth'] = S.rth.shift(1)
S['z'] = (S.F - S.F.shift(1).rolling(60, min_periods=40).mean()) / S.F.shift(1).rolling(60, min_periods=40).std()
S = S.dropna(subset=['z']).reset_index(drop=True)
print('boundary: first row', S.day.iloc[0].date(), 'last settlement used', S.last_ts.iloc[0], '< open 09:30 NY | sessions', len(S))
S['half'] = np.where(S.day.dt.year <= 2022, '20-22', '23-25')
P = {}
rho, p = stats.spearmanr(S.z, S.rth); P['T1'] = p / 2 if rho < 0 else 1 - p / 2
hr = S.groupby('half').apply(lambda g: stats.spearmanr(g.z, g.rth)[0]).round(3).to_dict()
print(f"T1 rho {rho:+.4f} one-sided p {P['T1']:.4f} | halves {hr} | terciles {S.groupby(pd.qcut(S.z, 3, labels=['low', 'mid', 'high'])).rth.mean().round(1).to_dict()}")
hi = S.z.shift(1).rolling(250, min_periods=120).quantile(2 / 3); lo = S.z.shift(1).rolling(250, min_periods=120).quantile(1 / 3)
S['side'] = np.where(S.z > hi, -1, np.where(S.z < lo, 1, 0))
X = S[S.side != 0].copy(); X['net'] = X.side * X.rth - 1.5
t_ = stats.ttest_1samp(X.net, 0); P['T2'] = t_.pvalue / 2 if t_.statistic > 0 else 1.0
rng = np.random.default_rng(117); sims = [(rng.choice([-1, 1], len(X)) * X.rth - 1.5).mean() for _ in range(1000)]
th = X.groupby('half').net.mean().round(2).to_dict()
print(f"T2 trades {len(X)} net {X.net.mean():+.2f} pt (${2 * X.net.mean():+.2f}/micro) win {(X.net > 0).mean():.0%} | halves {th} | placebo95 {np.percentile(sims, 95):+.2f}"
      f" | by year {X.groupby(X.day.dt.year).net.mean().round(1).to_dict()} | long {X[X.side > 0].net.mean():+.1f} short {X[X.side < 0].net.mean():+.1f}")
h = dict(zip(P, multipletests(list(P.values()), method='holm')[1].round(4)))
print('Holm', h)
print('T1 PASS', bool(rho < 0 and all(v < 0 for v in hr.values()) and h['T1'] < .05),
      '| T2 PASS', bool(all(v > 0 for v in th.values()) and h['T2'] < .05 and X.net.mean() > np.percentile(sims, 95)))
C = S.dropna(subset=['prev_rth', 'btc24'])
m = sm.OLS(C.rth, sm.add_constant(C[['z', 'btc24', 'prev_rth']])).fit(cov_type='HAC', cov_kwds={'maxlags': 5})
print('confound HAC: z coef', round(m.params['z'], 2), 'p', round(m.pvalues['z'], 3), '| btc24 p', round(m.pvalues['btc24'], 3), '| corr(z, btc24)', round(C.z.corr(C.btc24), 2))
