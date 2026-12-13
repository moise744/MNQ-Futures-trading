"""Full descriptive statistics of MNQ_CAA1 (filtered, frozen rule), 1 MNQ contract, net of 1.5 pt round turn.
Source: reports/mnq_caa1_filtered_trade_log_2020_2025.csv (inspected 2020-2025; descriptive, not confirmatory)."""
import numpy as np, pandas as pd
from scipy import stats
import sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'reports/mnq_caa1_filtered_trade_log_2020_2025.csv'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'reports/CAA1_FULL_STATISTICS.md'
COST = float(sys.argv[3]) if len(sys.argv) > 3 else 1.5
L = pd.read_csv(SRC)
L['ts'] = pd.to_datetime(L.entry_ts, utc=True).dt.tz_convert('America/New_York')
L['day'] = pd.to_datetime(L.trade_date); L = L.sort_values('ts').reset_index(drop=True)
u = L.net_pnl_usd; p = L.net_pnl_pts
out = []
def P(s=''): out.append(s); print(s)
def streak(x):
    best = cur = 0; worst = cw = 0
    for v in x:
        cur = cur + 1 if v > 0 else 0; cw = cw + 1 if v <= 0 else 0; best = max(best, cur); worst = max(worst, cw)
    return best, worst
def dd(eq):
    peak = eq.cummax(); d = eq - peak; i = d.idxmin(); start = eq[:i].idxmax() if i in eq.index else None
    rec = eq[i:][eq[i:] >= peak[i]]; return d.min(), start, i, (rec.index[0] if len(rec) else None)

P(f'# MNQ_CAA1 (filtered) — full statistics, 1 MNQ contract, net of {COST} pt (${COST*2:.2f}) per round turn | source {SRC}')
P(f'Period {L.day.min().date()} .. {L.day.max().date()} (trading starts June 2020 after the causal warm-ups)')
P('\n## Per trade')
w, l = u[u > 0], u[u <= 0]
P(f'Trades {len(L)} | long {(L.direction == "LONG").sum()} / short {(L.direction == "SHORT").sum()} | about {len(L) / ((L.day.max() - L.day.min()).days / 365.25):.0f} trades/yr')
P(f'Net per trade: mean {p.mean():+.2f} pt (${u.mean():+.2f}) | median {p.median():+.2f} pt | sd {p.std():.1f} pt | t-test p {stats.ttest_1samp(p, 0).pvalue:.3f}')
P(f'Win rate {len(w) / len(L):.1%} | avg win ${w.mean():.2f} | avg loss ${l.mean():.2f} | payoff {w.mean() / -l.mean():.2f} | profit factor {w.sum() / -l.sum():.2f}')
P(f'Best trade ${u.max():.2f} | worst trade ${u.min():.2f} | p5 ${u.quantile(.05):.2f} | p95 ${u.quantile(.95):.2f}')
bs, ws = streak(u); P(f'Longest winning streak {bs} trades | longest losing streak {ws} trades | gross mean {L.gross_pnl_pts.mean():+.2f} pt (cost eats {COST / L.gross_pnl_pts.mean():.0%} of gross)')
for dname, g in L.groupby('direction'): P(f'  {dname}: n {len(g)}, mean {g.net_pnl_pts.mean():+.2f} pt, win {(g.net_pnl_usd > 0).mean():.1%}, total ${g.net_pnl_usd.sum():,.0f}')
L['hr'] = L.ts.dt.hour
P('  by entry hour: ' + ', '.join(f'{h}:00 n{len(g)} {g.net_pnl_pts.mean():+.1f}pt' for h, g in L.groupby('hr')))

def period(freq, name):
    s = L.groupby(L.day.dt.to_period(freq)).net_pnl_usd.sum()
    P(f'\n## {name} (only periods with a trade: {len(s)})')
    P(f'Positive {(s > 0).mean():.1%} | negative {(s < 0).mean():.1%} | mean ${s.mean():+.2f} | median ${s.median():+.2f} | best ${s.max():+.2f} ({s.idxmax()}) | worst ${s.min():+.2f} ({s.idxmin()})')
    b, wst = streak(s); P(f'Longest positive run {b} | longest negative/flat run {wst}')
    return s
dly = period('D', 'Daily P&L'); wk = period('W', 'Weekly P&L'); mo = period('M', 'Monthly P&L')
allm = pd.period_range(L.day.min().to_period('M'), L.day.max().to_period('M'), freq='M')
mo_full = mo.reindex(allm, fill_value=0.0)
P(f'Calendar months incl. no-trade months: {len(mo_full)} | profitable {(mo_full > 0).sum()} | losing {(mo_full < 0).sum()} | zero {(mo_full == 0).sum()}')
P('\n## Monthly P&L table ($, 1 contract)')
tab = mo_full.to_frame('pnl'); tab['y'] = tab.index.year; tab['m'] = tab.index.month
piv = tab.pivot(index='y', columns='m', values='pnl').round(0); piv['YEAR'] = piv.sum(axis=1)
P(piv.fillna('').to_string())
P('\n## Yearly')
for y, g in L.groupby(L.day.dt.year):
    eq = g.net_pnl_usd.cumsum().reset_index(drop=True)
    P(f'{y}: trades {len(g)}, net ${g.net_pnl_usd.sum():+,.0f}, mean {g.net_pnl_pts.mean():+.2f} pt, win {(g.net_pnl_usd > 0).mean():.1%}, max DD ${(eq - eq.cummax()).min():,.0f}')
P('\n## Equity and drawdown (trade sequence)')
eq = u.cumsum(); m, s0, i, r = dd(eq)
P(f'Total net ${u.sum():+,.0f} | max drawdown ${m:,.0f} (from trade {s0} on {L.day[s0].date() if s0 is not None else "-"} to trade {i} on {L.day[i].date()}; recovered {"on " + str(L.day[r].date()) if r is not None else "NOT YET"})')
deq = dly.cumsum(); P(f'Daily-equity max drawdown ${(deq - deq.cummax()).min():,.0f}')
# Sharpe on all business days (0 on no-trade days)
bd = pd.bdate_range(L.day.min(), L.day.max()); ds = dly.copy(); ds.index = ds.index.to_timestamp(); ds = ds.reindex(bd, fill_value=0)
sr = ds.mean() / ds.std() * np.sqrt(252); P(f'Annualised Sharpe (daily, incl. no-trade days) {sr:.2f} | per-contract average ${u.sum() / ((L.day.max() - L.day.min()).days / 365.25):,.0f}/yr')
P('\n## Fresh 2026 Jan-May replay (MBO-built minute bars used as OHLCV; v22.483, roll-guarded)')
P('n=31 trades, mean net +1.98 pt, win 58.1%, total +$123, p .95 (positive but uninformative); 2020-25 reference +6.14 pt / 56.2%')
open(OUT, 'w', encoding='utf-8').write('\n'.join(out).replace('\n## ', '\n\n## ') + '\n')
