"""v24.13b diligence on the G2 DIX pass (descriptive; rule frozen). Controls: prior RTH return, prior 5-day return, overnight gap, VIX z."""
import pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd, statsmodels.api as sm
G = pd.read_csv('data/external_macro/squeezemetrics_dix_gex.csv', parse_dates=['date']).set_index('date').sort_index()
G['dz'] = (G.dix - G.dix.shift(1).rolling(60).mean()) / G.dix.shift(1).rolling(60).std()
G['hi'] = G.dz > G.dz.shift(1).rolling(250, min_periods=120).quantile(2 / 3)
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
X = pd.DataFrame([dict(day=pd.Timestamp(k), o=g.open.iloc[0], c=g.close.iloc[-1]) for k, g in sorted(D.items()) if len(g) == 390]).set_index('day')
X['net'] = (X.c - X.o - 1.5) / X.o * 1e4; X['rth'] = (X.c / X.o - 1) * 1e4
X['p_rth'] = X.rth.shift(1); X['p5'] = (X.c / X.c.shift(5) - 1).shift(1) * 1e4
X['gap'] = (X.o / X.c.shift(1) - 1) * 1e4   # roll-adjusted per year; year-boundary gaps dropped below
P = G.reindex(G.index.union(X.index)).ffill().shift(1).reindex(X.index)   # prior known date
X['hi'] = P.hi.astype(float); X['dz'] = P.dz; X['dixlvl'] = P.dix
X = X[(X.index.year <= 2025) & (X.index.to_series().dt.year == X.index.to_series().shift(1).dt.year)].dropna()
print('corr(dz, prior RTH ret)', round(X.dz.corr(X.p_rth), 3), ' corr(dz, prior 5d)', round(X.dz.corr(X.p5), 3), ' corr(dz, gap)', round(X.dz.corr(X.gap), 3))
for cols in (['hi'], ['hi', 'p_rth', 'p5', 'gap']):
    m = sm.OLS(X.net, sm.add_constant(X[cols])).fit(cov_type='HAC', cov_kwds=dict(maxlags=5)); print(cols, 'hi coef', round(m.params.hi, 2), 'p', round(m.pvalues.hi, 4))
X['dn'] = X.p_rth < 0
print('\nHIGH-minus-other by prior-day direction:\n', X.groupby(['dn', 'hi']).net.agg(['mean', 'size']).round(2))
X['dq'] = pd.qcut(X.dz, 5, labels=False)
print('\nquintile of DIX z (descriptive, full-sample cut):', X.groupby('dq').net.mean().round(2).to_dict())
h = X[X.hi == 1]; print('\nHIGH days: win', round((h.net > 0).mean(), 3), 'median', round(h.net.median(), 2), 'per yr', round(len(h) / 6, 1),
      '$/trade 1 micro', round((h.net / 1e4 * h.o * 2).mean(), 1))
print('without top-10 days mean', round(h.net.sort_values().iloc[:-10].mean(), 2), 'vs', round(h.net.mean(), 2))
