"""v23.8 DISCOVERY (RESEARCH_RULES.md v23 §8; family declared before running): does market PARTICIPATION change what MNQ's morning
move means? Branch J/L (market-internals proxy × move). OHLCV bars only (owner decision v23.7); 2020-2025 only (S2 sealed).
Data: MNQ RTH 1-min (rth_days cache); Dukascopy 1-min BID CFDs USA500, NVDA, AAPL, MSFT (broker quotes; a 4-series
participation PROXY, not true breadth -> DATA-LIMITED label).
Theory-guided hypothesis (stated before looking): a morning move carried broadly (the S&P and the mega-caps moving with
MNQ) reflects broad institutional flow that persists into the afternoon; a narrow move (MNQ moving while the others
don't) is fragile and fades.
Declared family (one family, 5 partitions + a monotonicity test):
  M = sign(MNQ 11:59 close - 09:30 open). A = number of {USA500, NVDA, AAPL, MSFT} whose 09:30->11:59 return has the same
  sign as M (0..4). Outcome = M * (MNQ 15:59 close - 11:59 close) - 1.5 (net pts, 1 trade/day).
  Report net by A = 0..4; Spearman rho(A, outcome); screens: 2020-22 vs 2023-25 same sign per partition, year-by-year.
Confound checks (reported): VIX>20 overlap (HVM), unconditional morning->afternoon baseline.
Anything interesting -> candidate selection (logged), NEVER confirmation here."""
import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
def load(sym):
    rows = []
    for f in sorted(glob.glob(f'data/dukascopy_index/{sym}/*.pkl')):
        if f[-14:-4] < '2026-01-01': rows += pickle.load(open(f, 'rb'))
    X = pd.DataFrame(rows, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index()
    X.index = pd.to_datetime(X.index, utc=True).tz_convert('America/New_York'); X = X[~X.index.duplicated()]
    return X
S = {k: load(k) for k in ['USA500IDXUSD', 'NVDAUSUSD', 'AAPLUSUSD', 'MSFTUSUSD']}
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
v = pd.read_csv('data/external_macro/fred_vixcls.csv', parse_dates=['observation_date']); v['x'] = pd.to_numeric(v.VIXCLS, errors='coerce'); v = v.dropna().set_index('observation_date').x
def px(X, ts, col):
    w = X.loc[ts - pd.Timedelta(minutes=2): ts]
    return float(w[col].iloc[-1]) if len(w) else np.nan
R = []; prev = None
for d in sorted(D):
    if pd.Timestamp(d) >= pd.Timestamp('2026-01-01'): break
    g = D[d]
    if len(g) < 390: prev = g; continue
    o, c = g.open.to_numpy(), g.close.to_numpy()
    ok = prev is None or abs(o[0] / prev.close.iloc[-1] - 1) <= .015; prev = g
    if not ok or c[149] == o[0]: continue
    M = np.sign(c[149] - o[0]); t0, t1 = g.index[0], g.index[149]
    agree = [];
    for k, X in S.items():
        a, b = px(X, t0, 'o'), px(X, t1, 'c')
        if not np.isfinite(a + b) or a == b: agree = None; break
        agree.append(np.sign(b - a) == M)
    if agree is None: continue
    vx = v[v.index < pd.Timestamp(d)]
    R.append(dict(day=pd.Timestamp(d), A=int(sum(agree)), M=M, net=M * (c[389] - c[149]) - 1.5, vix=vx.iloc[-1] if len(vx) else np.nan))
X = pd.DataFrame(R); X['half'] = np.where(X.day.dt.year <= 2022, '2020-22', '2023-25'); X.to_csv('reports/participation_state_days.csv', index=False)
print('days', len(X), '| baseline morning->afternoon net', round(X.net.mean(), 2), 'p', round(stats.ttest_1samp(X.net, 0).pvalue, 3))
print('A | n | net all | 2020-22 | 2023-25 | win | p(net)')
for a, g in X.groupby('A'):
    h = {k: gg.net.mean() for k, gg in g.groupby('half')}
    print(f'{a} | {len(g):4d} | {g.net.mean():+6.2f} | {h.get("2020-22", np.nan):+6.2f} | {h.get("2023-25", np.nan):+6.2f} | {(g.net > 0).mean():.2f} | {stats.ttest_1samp(g.net, 0).pvalue:.3f}')
rho = stats.spearmanr(X.A, X.net); print(f'Spearman rho(A, net) = {rho.correlation:+.3f} (p {rho.pvalue:.3f})')
for h, g in X.groupby('half'): r = stats.spearmanr(g.A, g.net); print(f'  {h}: rho {r.correlation:+.3f} (p {r.pvalue:.3f})')
for lab, m in [('VIX<=20', X.vix <= 20), ('VIX>20', X.vix > 20)]:
    g = X[m]; print(f'  {lab}: n={len(g)} rho {stats.spearmanr(g.A, g.net).correlation:+.3f} | A=4 net {g[g.A == 4].net.mean():+.2f} (n{(g.A == 4).sum()}) | A<=1 net {g[g.A <= 1].net.mean():+.2f} (n{(g.A <= 1).sum()})')
print('by year, A=4 vs A<=1 net:', {y: (round(g[g.A == 4].net.mean(), 1), round(g[g.A <= 1].net.mean(), 1)) for y, g in X.groupby(X.day.dt.year)})
