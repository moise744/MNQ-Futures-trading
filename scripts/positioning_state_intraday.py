"""v23.9 DISCOVERY (RESEARCH_RULES.md v23 §8; family declared before running). Positioning STATE x intraday MNQ behaviour.
Layer I (positioning) as a state for intraday outcomes; OHLCV bars only; 2020-2025 only (S2 sealed).
Theory-guided hypothesis (stated before looking): when leveraged funds are crowded SHORT NQ e-minis, forced covering makes
intraday selloffs get bought and rallies extend (higher long returns); crowded LONG -> liquidation (lower long returns).
State: P = (lev_long - lev_short) / open_interest from data/cftc_cot/nq_eminis_tff_weekly.csv, percentile rank vs the prior
104 reports (causal). POINT-IN-TIME: a report becomes usable only at its first-known time (engine.pit.cot_first_known:
Friday 15:30 ET of the report week); each session uses the latest report first-known before 09:30 that day.
Declared outcomes (one family):
  (a) afternoon long return: MNQ close 15:59 - close 11:59 (pts, gross), split by morning direction M = sign(11:59 - open);
  (b) whole-session long return: close 15:59 - open 09:30 (natural horizon).
Prediction: monotone DECREASING in P (Spearman rho < 0). Report terciles (low/mid/high P), rho, halves 2020-22 / 2023-25,
year-by-year sign of (low-tercile minus high-tercile). Net-of-cost profitability considered only if the state separates.
Anything interesting -> candidate selection, never confirmation here."""
import sys, pickle
sys.path.insert(0, '.')
import numpy as np, pandas as pd
from scipy import stats
from engine.pit import cot_first_known
C = pd.read_csv('data/cftc_cot/nq_eminis_tff_weekly.csv', parse_dates=['report_date']).sort_values('report_date').reset_index(drop=True)
C['net'] = (C.lev_long - C.lev_short) / C.open_interest
C['rank'] = [np.nan if i < 104 else (C.net.iloc[i - 104:i] < C.net.iloc[i]).mean() for i in range(len(C))]
C['first_known'] = cot_first_known(C.report_date)
C = C.dropna(subset=['rank'])
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); R = []; prev = None
for d in sorted(D):
    if pd.Timestamp(d) >= pd.Timestamp('2026-01-01'): break
    g = D[d]
    if len(g) < 390: prev = g; continue
    o, c = g.open.to_numpy(), g.close.to_numpy()
    ok = prev is None or abs(o[0] / prev.close.iloc[-1] - 1) <= .015; prev = g
    if not ok: continue
    t_open = g.index[0].tz_convert('UTC')
    known = C[C.first_known < t_open]
    if not len(known): continue
    r = known.iloc[-1]
    R.append(dict(day=pd.Timestamp(d), P=r['rank'], lag_days=(pd.Timestamp(d) - r.report_date).days, M=np.sign(c[149] - o[0]), aft=c[389] - c[149], sess=c[389] - o[0]))
X = pd.DataFrame(R); X['half'] = np.where(X.day.dt.year <= 2022, '2020-22', '2023-25'); X['tier'] = pd.cut(X.P, [-.01, 1 / 3, 2 / 3, 1.01], labels=['low(crowded short)', 'mid', 'high(crowded long)'])
print('sessions', len(X), '| report lag days: min', X.lag_days.min(), 'median', X.lag_days.median(), '(must be >= 3: Tuesday data known Friday)')
for out in ['aft', 'sess']:
    print(f'\n== outcome {out} (gross long pts)')
    for t, g in X.groupby('tier', observed=True):
        h = {k: gg[out].mean() for k, gg in g.groupby('half')}
        print(f'  {t:20s} n={len(g):4d} mean {g[out].mean():+7.2f} | 2020-22 {h.get("2020-22", np.nan):+7.2f} | 2023-25 {h.get("2023-25", np.nan):+7.2f}')
    r = stats.spearmanr(X.P, X[out]); print(f'  Spearman rho(P, {out}) = {r.correlation:+.3f} (p {r.pvalue:.3f})', {h: round(stats.spearmanr(g.P, g[out]).correlation, 3) for h, g in X.groupby('half')})
    yy = {y: round(g[g.tier.astype(str).str.startswith('low')][out].mean() - g[g.tier.astype(str).str.startswith('high')][out].mean(), 1) for y, g in X.groupby(X.day.dt.year)}
    print('  low-minus-high by year:', yy)
print('\n== afternoon by morning direction x state')
for (t, m), g in X.groupby(['tier', 'M'], observed=True):
    if m != 0: print(f'  {t:20s} morning {"UP  " if m > 0 else "DOWN"} n={len(g):4d} afternoon long {g.aft.mean():+7.2f}')
X.to_csv('reports/positioning_state_days.csv', index=False)
