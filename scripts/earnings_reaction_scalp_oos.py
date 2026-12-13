"""v22.510b: out-of-sample test of E7 (MNQ continuation after mega-cap after-hours earnings) on SEC EDGAR 8-K Item 2.02
acceptance times (data/sec_earnings_8k/, official, point-in-time). Frozen before results:
 (a) E7 exactly: R = close 16:10 - close 15:59, trade sign(R) 16:10 -> 16:54, one trade per day.
 (b) filing-anchored: t = acceptance minute (16:00-16:35 only); R = close(t+10) - close(t-1); trade t+10 -> t+45 (<=16:58),
     earliest filing of the day.  Cost 1.5 pt (2.5 sensitivity).
Samples: IN = original 5 names (AAPL AMZN GOOGL META MSFT) 2020-2023 (where E7 was seen);
OOS-names = NVDA AVGO TSLA COST NFLX days with no original-name filing; OOS-time = original names 2024-2026."""
import sys; sys.path.insert(0, '.')
import numpy as np, pandas as pd
from scipy import stats
from scripts.wsgta_method_backtest import load
d = load(); M = pd.concat([d['old'], d['new']]); M = M[~M.index.duplicated()].sort_index(); C = M.close
F = pd.read_csv('data/sec_earnings_8k/megacap_8k_item202_2020_2026.csv'); F['t'] = pd.to_datetime(F.accepted_utc).dt.tz_convert('America/New_York')
F = F[(F.t.dt.hour == 16) & (F.t.dt.minute <= 35)].copy(); F['day'] = F.t.dt.date; F['tm'] = F.t.dt.floor('min')
ORIG = {'AAPL', 'AMZN', 'GOOGL', 'META', 'MSFT'}
def p(ts): v = C.get(ts); return float(v) if v is not None else np.nan
rows = []
for day, g in F.groupby('day'):
    names = set(g.ticker); orig = bool(names & ORIG)
    grp = ('IN' if day.year <= 2023 else 'OOS-time') if orig else 'OOS-names'
    D = pd.Timestamp(day).tz_localize('America/New_York')
    a, b, e = p(D + pd.Timedelta('15:59:00')), p(D + pd.Timedelta('16:10:00')), p(D + pd.Timedelta('16:54:00'))
    if np.isfinite(a + b + e) and b != a: rows.append(dict(ver='a fixed', grp=grp, day=day, cont=np.sign(b - a) * (e - b)))
    t = g.tm.min(); a, b = p(t - pd.Timedelta(minutes=1)), p(t + pd.Timedelta(minutes=10)); e = p(min(t + pd.Timedelta(minutes=45), D + pd.Timedelta('16:58:00')))
    if np.isfinite(a + b + e) and b != a: rows.append(dict(ver='b anchored', grp=grp, day=day, cont=np.sign(b - a) * (e - b)))
T = pd.DataFrame(rows); T.to_csv('reports/earnings_reaction_scalp_oos_trades.csv', index=False)
for (v, gname), x in T.groupby(['ver', 'grp']):
    c = x.cont; print(f'{v:11s} {gname:10s} n={len(c):3d} gross={c.mean():+7.2f} net={c.mean()-1.5:+7.2f} net2.5={c.mean()-2.5:+7.2f} win={(c>1.5).mean():.2f} p={stats.ttest_1samp(c,0).pvalue:.3f}')
for v, x in T[T.grp != 'IN'].groupby('ver'):
    c = x.cont; print(f'{v:11s} ALL OOS    n={len(c):3d} gross={c.mean():+7.2f} net={c.mean()-1.5:+7.2f} win={(c>1.5).mean():.2f} p={stats.ttest_1samp(c,0).pvalue:.3f}')
