"""V1DM1 one-shot S2 confirmation, exactly per reports/FREEZE_V1DM1_V23_40.md."""
import pickle
import numpy as np, pandas as pd
from scipy import stats
import statsmodels.api as sm
A = pd.read_csv('data/cboe/vix1d_history.csv'); A['DATE'] = pd.to_datetime(A.DATE, format='%m/%d/%Y'); A = A.set_index('DATE').CLOSE.astype(float)
V = pd.read_csv('data/external_macro/fred_vixcls.csv', parse_dates=['observation_date']); V['VIXCLS'] = pd.to_numeric(V.VIXCLS, errors='coerce')
V = V.dropna().set_index('observation_date').VIXCLS
S = pd.concat([A.rename('v1d'), V.rename('vix')], axis=1).dropna(); S['R'] = np.log(S.v1d / S.vix)
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); keys = sorted(D)
rng = pd.Series({pd.Timestamp(k): D[k].high.max() - D[k].low.min() for k in keys})
rows = []
for k in keys:
    d = pd.Timestamp(k)
    if not (pd.Timestamp('2026-01-01') <= d <= pd.Timestamp('2026-05-31')): continue
    prev = S[S.index < d]
    if not len(prev) or (d - prev.index[-1]).days > 5: continue
    atr = rng[rng.index < d].iloc[-20:].mean()
    rows.append(dict(day=d, R=prev.R.iloc[-1], vix=prev.vix.iloc[-1], rng=rng[d] / atr))
X = pd.DataFrame(rows)
r = stats.spearmanr(X.R, X.rng, alternative='greater')
Z = X[['R', 'vix']]; Z = (Z - Z.mean()) / Z.std(); m = sm.OLS(X.rng, sm.add_constant(Z)).fit(cov_type='HAC', cov_kwds={'maxlags': 5})
print(f'S2 sessions {len(X)} ({X.day.min().date()}..{X.day.max().date()}) | Spearman {r.correlation:+.3f}, one-sided p {r.pvalue:.4f} | HAC beyond VIX {m.params.R:+.3f}/SD (p {m.pvalues.R:.4f})')
print('RESULT:', 'PASS' if (r.correlation > 0 and r.pvalue < .05) else 'FAIL')
