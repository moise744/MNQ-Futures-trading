"""v23.180 per reports/PREREG_SMALL_ACCOUNT_BOOK_V23_180.md (descriptive)."""
import numpy as np, pandas as pd
D = pd.read_csv('reports/book_daily_2020_2025.csv', index_col=0, parse_dates=True)
S = ['ODM1-T', 'NQES1', 'CAA1', 'OER1']
unit = {s: -D[s][D[s] < 0].mean() for s in S}; U = pd.DataFrame({s: D[s] / unit[s] for s in S})
print('unit = average losing day per micro:', {s: round(v) for s, v in unit.items()})
print('daily correlations of units:\n', U.corr().round(2).to_string())
SCH = {'ODM1-T alone 5%': {'ODM1-T': 0.05}, 'BOOK-A 4 x 2.5%': {s: 0.025 for s in S},
       'BOOK-B 4 x 1.25%': {s: 0.0125 for s in S}, 'BOOK-C ODM1-T 5% + 3 x 1.25%': {'ODM1-T': 0.05, 'NQES1': 0.0125, 'CAA1': 0.0125, 'OER1': 0.0125}}
months = [g.values for _, g in U[S].groupby(U.index.to_period('M'))]
for name, w in SCH.items():
    wv = np.array([w.get(s, 0.0) for s in S])
    eq = 200.0; mret = []
    for m in months:
        e0 = eq
        for row in m: eq *= max(1 + float(row @ wv), 0.0)
        mret.append(eq / e0 - 1 if e0 > 0 else 0)
    rng = np.random.default_rng(180); ends = []; dead = 0
    for _ in range(10000):
        e = 200.0; d_ = False
        for _m in range(36):
            for row in months[rng.integers(len(months))]:
                e *= max(1 + float(row @ wv), 0.0)
                if e <= 50: d_ = True; break
            if d_: break
        ends.append(e); dead += d_
    ends = np.array(ends); mret = np.array(mret)
    print(f"\n{name}: actual 2020-25 final ${eq:,.0f} | winning months {(mret > 0).mean():.0%} | 36 months: median ${np.median(ends):,.0f}, 10% worst ${np.percentile(ends, 10):,.0f}, "
          f"10% best ${np.percentile(ends, 90):,.0f}, P(end<$200) {(ends < 200).mean():.0%}, P(<=$50) {dead / 10000:.1%}")
