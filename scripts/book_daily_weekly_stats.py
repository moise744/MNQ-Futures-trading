"""Owner request 2026-10-18: daily/weekly statistics if all four candidates are combined (descriptive, in-sample MNQ 2020-2025).
One micro each (equal size) and the v23.135 equal-risk weights. No rule changes; components frozen."""
import json
import numpy as np, pandas as pd
idx = pd.bdate_range('2020-01-02', '2025-12-31')
od = pd.DataFrame([d for d in json.load(open('reports/odm1t_calendar.json')) if 'u' in d]); od['day'] = pd.to_datetime(od.date)
odm = od[od.day <= '2025-12-31'].set_index('day').u
nq = pd.read_csv('reports/nqes1_trades.csv', parse_dates=['day']).set_index('day').usd
ca = pd.read_csv('reports/mnq_caa1_filtered_LIMIT_trade_log_2020_2025.csv', parse_dates=['trade_date']).groupby('trade_date').net_pnl_usd.sum()
oe = pd.read_csv('reports/oer1_trades_2020_2025.csv', parse_dates=['day']); oe = (oe.set_index('day').pts * 2).groupby(level=0).sum()
S = pd.DataFrame({'ODM1-T': odm, 'NQES1': nq, 'CAA1': ca, 'OER1': oe}).reindex(idx).fillna(0)
W = {'ODM1-T': 1, 'NQES1': 1.21, 'CAA1': 2.06, 'OER1': 0.40}
def streak(x):
    m = c = 0
    for v in x:
        c = c + 1 if v < 0 else 0; m = max(m, c)
    return m
def rep(x, name):
    act = x[x != 0]; wk = x.resample('W-FRI').sum(); mo = x.resample('M').sum(); yr = x.resample('Y').sum(); eq = x.cumsum()
    print(f"\n== {name} ==")
    print(f"DAILY : avg per weekday ${x.mean():.2f} | days with a trade {len(act)} of {len(x)} ({len(act)/len(x):.0%}) | winning days {(act>0).mean():.0%} of trade days"
          f" | avg win day ${act[act>0].mean():.0f}, avg loss day ${act[act<0].mean():.0f} | best ${x.max():.0f}, worst ${x.min():.0f} | daily Sharpe {x.mean()/x.std():.3f}")
    print(f"WEEKLY: avg ${wk.mean():.0f} | winning weeks {(wk>0).mean():.0%} | losing {(wk<0).mean():.0%} | best ${wk.max():.0f}, worst ${wk.min():.0f} | longest losing-week streak {streak(wk)}"
          f" | weeks worse than -$500: {(wk<-500).sum()}")
    print(f"MONTHLY: avg ${mo.mean():.0f} | winning months {(mo>0).mean():.0%} | worst ${mo.min():.0f} | best ${mo.max():.0f}")
    print(f"YEARLY: {dict(zip(yr.index.year, yr.round().astype(int)))} | total ${x.sum():.0f} | max drawdown ${(eq-eq.cummax()).min():.0f}")
print('daily correlations:'); print(S.corr().round(2).to_string())
for c in S.columns: rep(S[c], c + ' alone (1 micro)')
rep(S.sum(1), 'ALL FOUR, 1 micro each')
rep((S * pd.Series(W)).sum(1), 'ALL FOUR, equal risk (weights ' + str(W) + ')')
pd.DataFrame({'equal_size': S.sum(1), 'equal_risk': (S * pd.Series(W)).sum(1), **S}).to_csv('reports/book_daily_2020_2025.csv')
