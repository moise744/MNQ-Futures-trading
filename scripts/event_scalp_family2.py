"""Event-timed MNQ scalps, family 2 (v22.511). Pre-registered before any result; one test per row on the signed gross
return in the stated direction, cost 1.5 pt, DEV 2020-22 / VAL 2023-25 (calendar events end 2024), Holm over the family.
  A1 10Y/30Y Treasury auction results 13:00: R 12:59->13:02, CONTINUATION 13:02->13:30
  A2 crude inventories 10:30: R 10:29->10:32, CONTINUATION 10:32->10:45
  A3 Powell speaks/testifies (RTH start times 09:30-15:00): R t-1 -> t+5, CONTINUATION t+5 -> t+30
  A4 monthly OPEX (3rd Friday): FADE the 09:30->14:00 move over 14:00->15:59 (dealer-hedging pin), vs the same rule on
     all other days as the control (reported, not a test)
  A5 last trading day of the month: FADE the month-to-date return (prior month-end close -> 15:00) over 15:00->15:59
     (pension/balanced-fund rebalancing), control = same rule on other days' last hour
Survival as v22.508/510."""
import sys; sys.path.insert(0, '.')
import numpy as np, pandas as pd
from scipy import stats
from scripts.wsgta_method_backtest import load
COST = 1.5
d = load(); M = pd.concat([d['old'], d['new']]); M = M[~M.index.duplicated()].sort_index(); C = M.close
def p(day, hm):
    v = C.get(pd.Timestamp(f'{day} {hm}', tz='America/New_York')); return float(v) if v is not None else np.nan
cal = pd.read_csv('data/econ_calendar/Economic_calendar_US.csv'); cal['d'] = pd.to_datetime(cal.date, format='%d/%m/%Y', errors='coerce')
cal['base'] = cal.event.str.replace(r'\s*\(.*\)', '', regex=True).str.strip(); cal = cal[(cal.importance == 'high') & (cal.d >= '2020-01-01')]
def et(t): return (pd.Timestamp('2000-01-01 ' + t) - pd.Timedelta(hours=5)).strftime('%H:%M')
rows = []
def add(test, day, val):
    if np.isfinite(val): rows.append(dict(test=test, day=pd.Timestamp(day), val=val))
def react(test, day, t0, t1, t2, sign=1):
    a, b, e = p(day, t0), p(day, t1), p(day, t2)
    if np.isfinite(a + b + e) and a != b: add(test, day, sign * np.sign(b - a) * (e - b))
for dd in sorted(set(cal[cal.base.isin(['10-Year Note Auction', '30-Year Bond Auction'])].d.dt.date)): react('A1 auction 13:00 cont', dd, '12:59', '13:02', '13:30')
for dd in sorted(set(cal[cal.base == 'Crude Oil Inventories'].d.dt.date)): react('A2 crude 10:30 cont', dd, '10:29', '10:32', '10:45')
pw = cal[cal.base.isin(['Fed Chair Powell Speaks', 'Fed Chair Powell Testifies'])].copy(); pw['t'] = pw.time.map(lambda t: et(t) if ':' in str(t) else None)
for _, r in pw.dropna(subset=['t']).drop_duplicates('d').iterrows():
    t = pd.Timestamp('2000-01-01 ' + r.t)
    if pd.Timestamp('2000-01-01 09:30') <= t <= pd.Timestamp('2000-01-01 15:00'):
        f = lambda m: (t + pd.Timedelta(minutes=m)).strftime('%H:%M'); react('A3 Powell cont', r.d.date(), f(-1), f(5), f(30))
rth = M[(M.index.time >= pd.Timestamp('09:30').time()) & (M.index.time <= pd.Timestamp('15:59').time())]
days = sorted(set(rth.index.date)); dfx = pd.DataFrame({'day': pd.to_datetime(days)})
dfx['opex'] = (dfx.day.dt.weekday == 4) & (dfx.day.dt.day.between(15, 21))
dfx['mend'] = dfx.day.dt.to_period('M') != dfx.day.shift(-1).dt.to_period('M')
last_close = {}
for i, r in dfx.iterrows():
    dd = r.day.date(); o, m14, c = p(dd, '09:30'), p(dd, '14:00'), p(dd, '15:59')
    if np.isfinite(o + m14 + c) and o != m14: add('A4 OPEX afternoon fade' if r.opex else 'A4c control fade (non-OPEX)', dd, -np.sign(m14 - o) * (c - m14))
    m15 = p(dd, '15:00'); prev_me = last_close.get('me')
    if prev_me is not None and np.isfinite(m15 + c) and m15 != prev_me:
        add('A5 month-end last-hour fade' if r.mend else 'A5c control fade (other days)', dd, -np.sign(m15 - prev_me) * (c - m15))
    if r.mend and np.isfinite(c): last_close['me'] = c
T = pd.DataFrame(rows); T['blk'] = T.day.dt.year.map(lambda y: 'DEV' if y <= 2022 else ('VAL' if y <= 2025 else 'F26'))
out = []
for name, g in T.groupby('test'):
    r = {'test': name}
    for b in ['DEV', 'VAL', 'F26']:
        x = g[g.blk == b].val; r[f'{b}_n'] = len(x); r[f'{b}_mean'] = x.mean() if len(x) else np.nan
        r[f'{b}_p'] = stats.ttest_1samp(x, 0).pvalue if len(x) > 2 else np.nan; r[f'{b}_net'] = r[f'{b}_mean'] - COST
    r['pool_p'] = stats.ttest_1samp(g[g.blk != 'F26'].val, 0).pvalue
    r['SURVIVES'] = bool(r['DEV_mean'] > COST and r['VAL_mean'] > COST and r['DEV_p'] < .05 and r['VAL_p'] < .05)
    out.append(r)
O = pd.DataFrame(out); tests = ~O.test.str.contains('control')
ps = O.loc[tests, 'pool_p']; order = ps.sort_values().index; m = len(ps); run = 0; O['holm'] = np.nan
for k, i in enumerate(order): run = max(run, min(1, (m - k) * ps[i])); O.loc[i, 'holm'] = run
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)
print(O.round(3).to_string(index=False)); T.to_csv('reports/event_scalp_family2_trades.csv', index=False)
