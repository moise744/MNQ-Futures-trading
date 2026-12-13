"""v23.10 DISCOVERY (RESEARCH_RULES.md v23 §8, §10/§74; family declared before running). Rates STATE x intraday MNQ; OHLCV bars;
2020-2025 only (S2 sealed). Layer K (macro/rates) as a state.
Prior context (research of record, not evidence): daily close-to-close MNQ after real-yield changes was MARGINAL (v22.87).
Questions (stated before looking):
 Q1 (harvest/natural horizon): does any rate effect accrue OVERNIGHT (prior close -> open) or during RTH (open -> close)?
 Q2 (state x intraday): after a large real-yield RISE, are MNQ's intraday moves weaker (discount-rate pressure)?
State: dY = change in FRED DFII10 (10y real yield) from day d-2 to d-1 (both published before the open of day d -> PIT).
Declared outcomes by dY tercile (low/mid/high), gross long points:
  (a) overnight: open_d - close_{d-1};  (b) RTH session: close_d - open_d;  (c) afternoon: close_d - close_11:59.
Prediction: all three DECREASING in dY (Spearman rho < 0), with Q1 answered by which of (a)/(b) carries it.
Screens: halves 2020-22 / 2023-25, year-by-year sign of low-minus-high, HAC-robust regression slope (daily state).
Also reported: nominal DGS10 as a robustness proxy. Anything interesting -> candidate selection, never confirmation."""
import pickle
import numpy as np, pandas as pd, statsmodels.api as sm
from scipy import stats
def fred(path, col):
    x = pd.read_csv(path, parse_dates=[0]); x.columns = ['d', 'v']; x['v'] = pd.to_numeric(x.v, errors='coerce')
    return x.dropna().set_index('d').v
RY, NY_ = fred('data/external_macro/fred_dfii10.csv', 'DFII10'), fred('data/external_macro/fred_dgs10.csv', 'DGS10')
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); R = []; prev = None
def dstate(S, day):
    s = S[S.index < pd.Timestamp(day)]
    return (s.iloc[-1] - s.iloc[-2]) if len(s) >= 2 else np.nan   # d-2 -> d-1 change, known before the open
for d in sorted(D):
    if pd.Timestamp(d) >= pd.Timestamp('2026-01-01'): break
    g = D[d]
    if len(g) < 390: prev = g; continue
    o, c = g.open.to_numpy(), g.close.to_numpy()
    if prev is None or abs(o[0] / prev.close.iloc[-1] - 1) > .015: prev = g; continue
    R.append(dict(day=pd.Timestamp(d), dY=dstate(RY, d), dN=dstate(NY_, d), on=o[0] - prev.close.iloc[-1], rth=c[389] - o[0], aft=c[389] - c[149]))
    prev = g
X = pd.DataFrame(R).dropna(); X['half'] = np.where(X.day.dt.year <= 2022, '2020-22', '2023-25')
for state in ['dY', 'dN']:
    X['tier'] = pd.qcut(X[state].rank(method='first'), 3, labels=['low (yields fell)', 'mid', 'high (yields rose)'])
    print(f'\n######## state {state} ({"real" if state == "dY" else "nominal"} 10y change, d-2 -> d-1)  n={len(X)}')
    for out, lab in [('on', 'overnight'), ('rth', 'RTH session'), ('aft', 'afternoon')]:
        print(f'  == {lab}')
        for t, g in X.groupby('tier', observed=True):
            h = {k: gg[out].mean() for k, gg in g.groupby('half')}
            print(f'     {t:20s} n={len(g):4d} mean {g[out].mean():+7.2f} | 2020-22 {h["2020-22"]:+7.2f} | 2023-25 {h["2023-25"]:+7.2f}')
        r = stats.spearmanr(X[state], X[out]); m = sm.OLS(X[out], sm.add_constant(X[[state]])).fit(cov_type='HAC', cov_kwds={'maxlags': 5})
        yy = {y: round(g[g.tier.astype(str).str.startswith('low')][out].mean() - g[g.tier.astype(str).str.startswith('high')][out].mean(), 1) for y, g in X.groupby(X.day.dt.year)}
        print(f'     rho {r.correlation:+.3f} (p {r.pvalue:.3f}) | HAC slope p {m.pvalues[state]:.3f} | low-minus-high by year {yy}')
X.to_csv('reports/rates_state_days.csv', index=False)
