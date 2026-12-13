"""v24.4 descriptive: $500 account, ODM1-T rule (TOP days) vs the frozen ML-004 ridge picks, on era B 2020-25
(the model's out-of-sample test era). Risk 5% (and 4%) of equity per trade in R; block bootstrap of whole months,
36 months, 10,000 paths; backtest and realistic (-0.06R per trade) edges; ruin = equity <= 25% of start."""
import numpy as np, pandas as pd

import sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'reports/ml/models/ML-004-LIN/era_B_all_days.csv'
D = pd.read_csv(SRC, parse_dates=['day']).sort_values('day')
books = {'ODM1-T rule': D[D.tier == 'TOP'], 'ML-004 picks': D[D['take']]}
months = pd.period_range(D.day.min(), D.day.max(), freq='M')


def mc(R, days, f, hc, n=10000, start=500.0):
    g = pd.Series(R - hc).groupby(days.dt.to_period('M').values)
    by = {m: v.values for m, v in g}
    blocks = [by.get(m, np.array([])) for m in months]                 # months with no trade stay in the bootstrap as flat months
    rng = np.random.default_rng(244); ends, dead = np.empty(n), 0
    for k in range(n):
        e = start; dd = False
        for b in (blocks[i] for i in rng.integers(len(blocks), size=36)):
            for r in np.atleast_1d(b):
                e += f * e * r
                if e <= 0.25 * start: dd = True; break
            if dd: break
        ends[k] = e; dead += dd
    return np.median(ends), np.percentile(ends, 10), np.percentile(ends, 90), dead / n


print(f"{SRC}: {D.day.min().date()} .. {D.day.max().date()} | ML picks {len(books['ML-004 picks'])}, rule {len(books['ODM1-T rule'])}")
for name, g in books.items():
    yrs = (D.day.max() - D.day.min()).days / 365.25
    e = 500.0; eq = []
    for r in g.R.values: e += 0.05 * e * r; eq.append(e)
    eq = pd.Series(eq, index=g.day.values); peak = eq.cummax(); dd = (eq / peak - 1).min()
    mon = g.groupby(g.day.dt.to_period('M')).R.sum()
    yr = (pd.Series(np.r_[500.0, eq.values][1:], index=g.day.values).groupby(g.day.dt.year.values).last())
    print(f"\n{name}: {len(g)/yrs:.0f} trades/yr, mean {g.R.mean():+.3f}R, win {(g.R > 0).mean():.0%}, per-trade Sharpe {g.R.mean()/g.R.std():.3f}, "
          f"total {g.R.sum()/yrs:.1f}R/yr | months traded {len(mon)}, winning {(mon > 0).mean():.0%}, worst month {mon.min():+.2f}R")
    print(f"  actual order at 5% from $500: end ${e:,.0f}, worst drop {dd:.0%}; year-end equity " + ', '.join(f'{y}: ${v:,.0f}' for y, v in yr.items()))
    for f in (0.04, 0.05):
        a = mc(g.R.values, g.day, f, 0.0); b = mc(g.R.values, g.day, f, 0.06)
        print(f"  {f:.0%} risk, 36 months: backtest median ${a[0]:,.0f} (10% worst ${a[1]:,.0f}, 10% best ${a[2]:,.0f}, ruin {a[3]:.1%}) | "
              f"realistic median ${b[0]:,.0f} (10% worst ${b[1]:,.0f}, ruin {b[3]:.1%})")
