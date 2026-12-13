"""v23.202 descriptive: ODM1-T daily / weekly / monthly / yearly statistics for the owner's web page.
Source: reports/odm1t_calendar.json (frozen ODM1-T rule, MNQ 2020-07..2026-05, every session incl. no-signal days).
Two modes: FIXED = 1 MNQ micro per trade (net $, 1.5 pt cost); ACCOUNT = $500 start, 5% of equity risked per trade (compounding).
Backtest only; 2026 Jan-May is descriptive (the ODM1 family touched 2026 earlier)."""
import json
import numpy as np, pandas as pd

C = pd.DataFrame(json.load(open('reports/odm1t_calendar.json'))); C['date'] = pd.to_datetime(C.date)
C = C[C.date >= '2020-07-01'].sort_values('date').reset_index(drop=True)
C['trade'] = C.R.notna()
eq = 500.0; acct = []
for r in C.R.fillna(0).values:
    pnl = 0.05 * eq * r; eq += pnl; acct.append(pnl)
C['acct'] = acct; C['fixed'] = C.u.fillna(0.0)
print(f"sessions {len(C)}, trades {C.trade.sum()}, fixed total ${C.fixed.sum():,.0f}, account $500 -> ${eq:,.0f}")


def streak(x):
    s = m = 0
    for v in x: s = s + 1 if v < 0 else 0; m = max(m, s)
    return int(m)


def period_stats(df, col, freq):
    g = df.groupby(df.date.dt.to_period(freq)).agg(pnl=(col, 'sum'), trades=('trade', 'sum'))
    t = g[g.trades > 0].pnl
    return dict(periods=int(len(g)), with_trade=int(len(t)), pos=float((t > 0).mean()), neg=float((t < 0).mean()),
                avg=float(t.mean()), median=float(t.median()), best=float(t.max()), worst=float(t.min()),
                streak=streak(t.values), zero=int((g.trades == 0).sum()))


out = {'meta': dict(first=str(C.date.min().date()), last=str(C.date.max().date()), sessions=int(len(C)), trades=int(C.trade.sum()))}
for mode in ('fixed', 'acct'):
    curve = (C[mode].cumsum() + (500 if mode == 'acct' else 0)).round(2)
    peak = np.maximum.accumulate(np.r_[500.0 if mode == 'acct' else 0.0, curve.values])[1:]
    dd = curve.values - peak
    tr = C[C.trade]
    m = dict(total=float(C[mode].sum()), end=float(curve.iloc[-1]), max_dd=float(dd.min()),
             max_dd_pct=float((curve.values / np.where(peak == 0, np.nan, peak) - 1).min()) if mode == 'acct' else None,
             win=float((tr[mode] > 0).mean()), avg_trade=float(tr[mode].mean()), best_trade=float(tr[mode].max()), worst_trade=float(tr[mode].min()),
             trade_streak=streak(tr[mode].values),
             daily=period_stats(C, mode, 'D'), weekly=period_stats(C, mode, 'W-FRI'), monthly=period_stats(C, mode, 'M'), yearly=period_stats(C, mode, 'Y'))
    W = C.groupby(C.date.dt.to_period('W-FRI')).agg(pnl=(mode, 'sum'), trades=('trade', 'sum'))
    M = C.groupby(C.date.dt.to_period('M')).agg(pnl=(mode, 'sum'), trades=('trade', 'sum'))
    Y = C.groupby(C.date.dt.year).agg(pnl=(mode, 'sum'), trades=('trade', 'sum'), wins=(mode, lambda s: int((s > 0).sum())))
    if mode == 'acct':
        start = (curve - C[mode]).groupby(C.date.dt.year).first(); Y['pct'] = (Y.pnl / start).round(4)
        startm = (curve - C[mode]).groupby(C.date.dt.to_period('M')).first(); M['pct'] = (M.pnl / startm).round(4)
    m['curve'] = [[str(d.date()), v] for d, v in zip(C.date, curve)][::1]
    m['weeks'] = [[str(p.end_time.date()), round(float(r.pnl), 2), int(r.trades)] for p, r in W.iterrows()]
    m['months'] = [[str(p), round(float(r.pnl), 2), int(r.trades)] + ([float(r.pct)] if mode == 'acct' else []) for p, r in M.iterrows()]
    m['years'] = [[int(y), round(float(r.pnl), 2), int(r.trades), int(r.wins)] + ([float(r.pct)] if mode == 'acct' else []) for y, r in Y.iterrows()]
    out[mode] = m
    print(mode, {k: (round(v, 2) if isinstance(v, float) else v) for k, v in m.items() if k in ('total', 'end', 'max_dd', 'win', 'avg_trade')})
    for k in ('daily', 'weekly', 'monthly', 'yearly'): print('  ', k, {a: (round(b, 3) if isinstance(b, float) else b) for a, b in m[k].items()})
out['trades'] = [[str(r.date.date()), r.d, round(float(r.e), 2), round(float(r.r), 1), round(float(r.p), 2), round(float(r.R), 3), r.x, r.why,
                  round(float(r.fixed), 2), round(float(r.acct), 2)] for r in C[C.trade].itertuples()]
dow = C[C.trade].groupby(C[C.trade].date.dt.dayofweek).agg(n=('fixed', 'size'), avg=('fixed', 'mean'), win=('fixed', lambda s: float((s > 0).mean())))
out['weekday'] = [[int(i), int(r.n), round(float(r.avg), 2), round(float(r.win), 3)] for i, r in dow.iterrows()]
json.dump(out, open('reports/odm1t_period_stats_v23_202.json', 'w'), separators=(',', ':'))
