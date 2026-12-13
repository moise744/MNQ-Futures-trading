"""VIX1D/VIX state -> MNQ, per reports/PREREG_VIX1D_0DTE_STATE_V23_40.md (2023-04-25..2025-12-31)."""
import pickle
import numpy as np, pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
NY = 'America/New_York'
A = pd.read_csv('data/cboe/vix1d_history.csv'); A['DATE'] = pd.to_datetime(A.DATE, format='%m/%d/%Y'); A = A.set_index('DATE').CLOSE.astype(float)
V = pd.read_csv('data/external_macro/fred_vixcls.csv', parse_dates=['observation_date']); V['VIXCLS'] = pd.to_numeric(V.VIXCLS, errors='coerce')
V = V.dropna().set_index('observation_date').VIXCLS
S = pd.concat([A.rename('v1d'), V.rename('vix')], axis=1).dropna(); S = S[S.index >= '2023-04-24']
S['R'] = np.log(S.v1d / S.vix)
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); keys = sorted(D)
rng = pd.Series({pd.Timestamp(k): D[k].high.max() - D[k].low.min() for k in keys})
rows = []
for i, k in enumerate(keys):
    d = pd.Timestamp(k)
    if not (pd.Timestamp('2023-04-25') <= d < pd.Timestamp('2026-01-01')): continue
    prev = S[S.index < d]
    if not len(prev) or (d - prev.index[-1]).days > 5: continue
    g = D[k]; c = g.close
    c959, c1000, c1559 = (c.get(pd.Timestamp(f'{k} {t}', tz=NY)) for t in ('09:59', '10:00', '15:59'))
    if None in (c959, c1000, c1559): continue
    atr = rng[rng.index < d].iloc[-20:].mean()
    rows.append(dict(day=d, R=prev.R.iloc[-1], vix=prev.vix.iloc[-1], rng=(g.high.max() - g.low.min()) / atr,
                     oc=c1559 - g.open.iloc[0], F=c959 - g.open.iloc[0], Y=c1559 - c1000))
X = pd.DataFrame(rows); X['half'] = np.where(X.day < '2024-07-01', 'H1', 'H2')
print('sessions', len(X), X.day.min().date(), X.day.max().date())
ps = []
r = stats.spearmanr(X.R, X.rng); Z = X[['R', 'vix']]; Z = (Z - Z.mean()) / Z.std()
m = sm.OLS(X.rng, sm.add_constant(Z)).fit(cov_type='HAC', cov_kwds={'maxlags': 5}); ps.append(m.pvalues.R)
print(f'M1 R -> range/ATR: rho {r.correlation:+.3f} | HAC beyond VIX: R {m.params.R:+.3f}/SD (p {m.pvalues.R:.4f}), vix {m.params.vix:+.3f} | halves', {h: round(stats.spearmanr(g.R, g.rng).correlation, 3) for h, g in X.groupby('half')})
r = stats.spearmanr(X.R, X.oc); ps.append(r.pvalue)
print(f'D1 R -> open-close: rho {r.correlation:+.3f} p {r.pvalue:.3f} | halves', {h: round(stats.spearmanr(g.R, g.oc).correlation, 3) for h, g in X.groupby('half')})
Fs = X.F / X.F.std(); Rs = (X.R - X.R.mean()) / X.R.std(); Z = pd.DataFrame({'F': Fs, 'R': Rs, 'FR': Fs * Rs})
m = sm.OLS(X.Y, sm.add_constant(Z)).fit(cov_type='HAC', cov_kwds={'maxlags': 5}); ps.append(m.pvalues.FR / 2 if m.params.FR > 0 else 1 - m.pvalues.FR / 2)
print(f'I1 Y ~ F + R + F*R: F*R {m.params.FR:+.2f} (one-sided p {ps[-1]:.3f}), F {m.params.F:+.2f} | halves',
      {h: round(sm.OLS(X.Y[g.index], sm.add_constant(Z.loc[g.index])).fit().params.FR, 2) for h, g in X.groupby('half')})
print('Holm:', np.round(multipletests(ps, method='holm')[1], 3))
X['cut'] = X.R.shift(1).rolling(120, min_periods=60).quantile(2 / 3); H = X[X.R > X.cut]; L = X[(X.R <= X.cut) & X.cut.notna()]
for nm, G in (('high-R', H), ('other', L)):
    net = np.sign(G.F) * G.Y - 1.5; print(f'follow-F {nm}: net {net.mean():+.2f} (n{len(net)}, p {stats.ttest_1samp(net, 0).pvalue:.3f}) halves', {h: round(net[g.index].mean(), 1) for h, g in G.groupby('half')})
