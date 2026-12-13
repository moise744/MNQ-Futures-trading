"""CAA1 scaling and income model (v23.47). Descriptive/engineering, on the LIMIT-entry trade log (2020-2025, inspected).
Two edge scenarios: BACKTEST (as logged) and REALISTIC (each trade shifted down so the mean equals the joint-robustness
median cell, +3.04 pt; v23.41). Monte Carlo = bootstrap of whole calendar weeks (keeps within-week clustering), 10,000
simulated years. Scaling cost: extra slippage per side 0.25 pt * sqrt(N / (0.02 * median minute volume ~3,700)) (v22.532
model, disclosed assumption). Capital rule: account such that the 99th-percentile 1-year drawdown <= 20% of the account."""
import numpy as np, pandas as pd
rng = np.random.default_rng(7)
L = pd.read_csv('reports/mnq_caa1_filtered_LIMIT_trade_log_2020_2025.csv', parse_dates=['trade_date'])
L['wk'] = L.trade_date.dt.to_period('W')
weeks_all = pd.period_range(L.wk.min(), L.wk.max(), freq='W')
REAL_SHIFT = L.net_pnl_pts.mean() - 3.04
out = []
def P(s=''): out.append(s); print(s)
def sim(pts_per_trade, n_contracts, extra_slip):
    w = {k: g.values for k, g in pts_per_trade.groupby(L.wk)}
    wl = [w.get(k, np.array([])) for k in weeks_all]
    yrs = []
    for _ in range(10000):
        pick = rng.integers(0, len(wl), 52)
        weekly = np.array([((wl[i] - 2 * extra_slip) * 2 * n_contracts).sum() for i in pick])   # $; 2 sides of slippage
        months = weekly.reshape(13, 4).sum(1)
        eq = np.cumsum(weekly); dd = (eq - np.maximum.accumulate(np.r_[0, eq])[1:]).min()
        yrs.append((weekly.sum(), (weekly < 0).mean(), (months < 0).mean(), months.min(), dd, (weekly.sum() < 0)))
    return pd.DataFrame(yrs, columns=['year', 'losing_wk', 'losing_mo', 'worst_mo', 'maxdd', 'losing_yr'])
P('# CAA1 scaling and income model (limit entry, 1 MNQ = $2/pt; Monte Carlo of 10,000 years from 2020-2025 weeks)')
P(f'Trades/yr about {len(L) / 5.55:.0f}; backtest mean {L.net_pnl_pts.mean():+.2f} pt/trade; REALISTIC scenario shifts each trade by -{REAL_SHIFT:.2f} pt (mean +3.04).')
for name, pts in (('BACKTEST', L.net_pnl_pts), ('REALISTIC', L.net_pnl_pts - REAL_SHIFT)):
    P(f'\n## {name} edge: per contract')
    S = sim(pts, 1, 0.0)
    P(f'Year: median ${S.year.median():,.0f} | p5 ${S.year.quantile(.05):,.0f} | p95 ${S.year.quantile(.95):,.0f} | P(losing year) {S.losing_yr.mean():.1%}')
    P(f'Month (4 weeks): mean ${S.year.mean() / 13:,.0f} | P(losing month) {S.losing_mo.mean():.1%} | typical worst month in a year ${S.worst_mo.median():,.0f} | Week: P(losing week) {S.losing_wk.mean():.1%}')
    P(f'1-year max drawdown: median ${S.maxdd.median():,.0f} | p95 ${S.maxdd.quantile(.05):,.0f} | p99 ${S.maxdd.quantile(.01):,.0f}')
    P(f'\n| Contracts | Extra slip/side | Median $/yr | Median $/month | p5 year | p99 1-yr drawdown | Capital (p99 DD <= 20%) | Return on that capital |')
    P('|---|---|---|---|---|---|---|---|')
    for n in (1, 2, 3, 5, 10, 20):
        slip = 0.25 * np.sqrt(n / (0.02 * 3700)) if n > 1 else 0.0
        S = sim(pts, n, slip); cap = -S.maxdd.quantile(.01) / 0.20
        P(f'| {n} | {slip:.2f} pt | ${S.year.median():,.0f} | ${S.year.median() / 12:,.0f} | ${S.year.quantile(.05):,.0f} | ${S.maxdd.quantile(.01):,.0f} | ${cap:,.0f} | {S.year.median() / cap:.0%} |')
# loss-reduction rules not yet tested: daily $ loss cap and weekly $ loss cap (per contract), both halves
L['half'] = np.where(L.trade_date.dt.year <= 2022, 'H1', 'H2')
def capped(daycap=None, wkcap=None):
    keep = []; dsum = {}; wsum = {}
    for r in L.itertuples():
        d, w = r.trade_date, r.wk
        stop = (daycap is not None and dsum.get(d, 0) <= -daycap) or (wkcap is not None and wsum.get(w, 0) <= -wkcap)
        keep.append(not stop)
        if not stop: dsum[d] = dsum.get(d, 0) + r.net_pnl_usd; wsum[w] = wsum.get(w, 0) + r.net_pnl_usd
    X = L[np.array(keep)]
    res = {}
    for h, g in X.groupby('half'):
        dly = g.groupby('trade_date').net_pnl_usd.sum(); eq = dly.cumsum(); res[h] = (g.net_pnl_usd.sum(), (eq - eq.cummax()).min())
    return res
P('\n## Loss caps (1 contract, $): total / max drawdown by half (H1 2020-22, H2 2023-25)')
for lab, a in (('none', {}), ('daily cap $100', {'daycap': 100}), ('daily cap $150', {'daycap': 150}), ('weekly cap $200', {'wkcap': 200}), ('weekly cap $300', {'wkcap': 300})):
    r = capped(**a); P(f'- {lab}: H1 ${r["H1"][0]:,.0f} / DD ${r["H1"][1]:,.0f} | H2 ${r["H2"][0]:,.0f} / DD ${r["H2"][1]:,.0f}')
# portfolio with D2N (1 contract each), monthly
D = pd.read_csv('reports/mbo_d2n_trade_log_full_2020_2026.csv', parse_dates=['entry_date']); D = D[D.entry_date.dt.year <= 2025]
mc = L.groupby(L.trade_date.dt.to_period('M')).net_pnl_usd.sum(); md = D.groupby(D.entry_date.dt.to_period('M')).net_usd.sum()
idx = pd.period_range('2020-06', '2025-12', freq='M'); mc, md = mc.reindex(idx, fill_value=0), md.reindex(idx, fill_value=0); both = mc + md
P('\n## CAA1 + D2N (1 contract each, backtest), monthly 2020-06..2025-12')
for lab, s in (('CAA1 alone', mc), ('D2N alone', md), ('CAA1 + D2N', both)):
    eq = s.cumsum(); P(f'- {lab}: total ${s.sum():,.0f}, losing months {(s < 0).sum()}/{len(s)}, worst month ${s.min():,.0f}, max DD ${(eq - eq.cummax()).min():,.0f}')
P(f'- monthly correlation CAA1 vs D2N: {mc.corr(md):+.2f}')
open('reports/CAA1_SCALING_INCOME_MODEL.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
