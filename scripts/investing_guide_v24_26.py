"""v24.26 descriptive: what a lump sum or a regular plan in a US index fund turned into, over every historical start month.
S&P 500: Shiller monthly with dividends (1950-2023-09) + FRED SP500 month-ends (2023-10..2026-10, dividend yield 1.3%/yr assumed, disclosed).
Nasdaq-100: FRED NASDAQ100 month-ends 1986-2026, PRICE ONLY (dividends about 0.6-0.9%/yr left out: conservative).
Fund costs: S&P 0.07%/yr, Nasdaq 0.20%/yr. Output feeds the guide page."""
import json
import numpy as np, pandas as pd

x = pd.read_excel('data/long_history/shiller_ie_data.xls', sheet_name='Data', header=7)
x = x[pd.to_numeric(x.Date, errors='coerce').notna()].copy()
x['P'] = pd.to_numeric(x.P, errors='coerce'); x['D'] = pd.to_numeric(x.D, errors='coerce').ffill()
y = x.Date.astype(float); x['m'] = pd.to_datetime((y // 1).astype(int).astype(str) + '-' + (((y % 1) * 100).round().astype(int)).astype(str).str.zfill(2) + '-01')
x = x.dropna(subset=['P']).set_index('m')
tr = (x.P + x.D / 12) / x.P.shift(1) - 1                                  # Shiller monthly total return
spf = pd.read_csv('data/options_snapshots/fred_SP500.csv', parse_dates=['observation_date']).set_index('observation_date').SP500
spf = pd.to_numeric(spf, errors='coerce').dropna().resample('MS').first()
ext = (spf / spf.shift(1) - 1 + 0.013 / 12).loc['2023-10-01':'2026-10-01']
sp = pd.concat([tr.loc['1950-01-01':'2023-09-01'], ext]).dropna() - 0.0007 / 12
nq = pd.read_csv('data/long_history/fred_NASDAQ100_1986_2026.csv', parse_dates=['observation_date']).set_index('observation_date').NASDAQ100
nq = pd.to_numeric(nq, errors='coerce').dropna().resample('MS').first()
nq = (nq / nq.shift(1) - 1).dropna().loc[:'2026-10-01'] - 0.0020 / 12
# boundary checks: known calendar-year price moves
print('check: Nasdaq-100 2008 price', round(float((1 + nq.loc['2008-02-01':'2009-01-01']).prod() - 1) * 100, 1), '% (actual about -42%);',
      'S&P 2008 total', round(float((1 + sp.loc['2008-02-01':'2009-01-01']).prod() - 1) * 100, 1), '% (actual about -37%)')

out = {}
for name, r in (('sp500', sp), ('nasdaq100', nq)):
    g = (1 + r).values; idx = r.index; res = {'start': str(idx[0].date()), 'end': str(idx[-1].date())}
    for yrs in (1, 3, 5, 10, 20):
        n = 12 * yrs
        if len(g) <= n: continue
        mult = np.array([g[i:i + n].prod() for i in range(len(g) - n + 1)])
        dd = []
        for i in range(len(g) - n + 1):
            p = np.cumprod(g[i:i + n]); dd.append((p / np.maximum.accumulate(np.concatenate([[1], p]))[1:]).min() - 1)
        # regular plan: equal amount every 3 months, value / total paid
        plan = []
        for i in range(len(g) - n + 1):
            v = 0.0; paid = 0
            for k in range(n):
                if k % 3 == 0: v += 1; paid += 1
                v *= g[i + k]
            plan.append(v / paid)
        q = lambda a, p: float(np.percentile(a, p))
        worst_i = int(np.argmin(mult))
        res[str(yrs)] = dict(n=len(mult), worst=float(mult.min()), p10=q(mult, 10), median=q(mult, 50), p90=q(mult, 90), best=float(mult.max()),
                             p_loss=float((mult < 1).mean()), worst_start=str(idx[worst_i].date()), median_drop=float(np.median(dd)), worst_drop=float(min(dd)),
                             plan_worst=float(min(plan)), plan_p10=q(plan, 10), plan_median=q(plan, 50), plan_p90=q(plan, 90), plan_p_loss=float((np.array(plan) < 1).mean()))
    yr = (1 + r).groupby(r.index.year).prod() - 1
    res['calendar_years'] = {int(k): round(float(v) * 100, 1) for k, v in yr.items() if (r.index.year == k).sum() == 12}
    res['cagr'] = float(np.prod(g) ** (12 / len(g)) - 1)
    out[name] = res
    print(f"\n{name} {res['start']} -> {res['end']}: average yearly growth {res['cagr'] * 100:.1f}%")
    for yrs in ('1', '3', '5', '10', '20'):
        if yrs in res:
            s = res[yrs]
            print(f"  {yrs:>2} yr (n {s['n']}): x{s['worst']:.2f} worst (start {s['worst_start']}) | x{s['p10']:.2f} p10 | x{s['median']:.2f} median | x{s['p90']:.2f} p90 | x{s['best']:.2f} best | "
                  f"loss {s['p_loss']:.0%} | typical dip {s['median_drop']:.0%}, worst dip {s['worst_drop']:.0%} | quarterly plan median x{s['plan_median']:.2f}, worst x{s['plan_worst']:.2f}, loss {s['plan_p_loss']:.0%}")
json.dump(out, open('reports/investing_guide_v24_26.json', 'w'), indent=1)
