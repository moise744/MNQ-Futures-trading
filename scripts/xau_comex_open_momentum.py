"""v23.167 per reports/PREREG_XAU_COMEX_OPEN_MOMENTUM_V23_167.md (gold COMEX-open momentum, XGO family)."""
import sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, '.')
from engine.xauusd_corpus import load_range
NY = 'America/New_York'


def sessions():
    X = load_range('2007-01-01', '2023-12-31').set_index('timestamp'); X.index = X.index.tz_convert(NY)
    X = X[X.index.dayofweek < 5]; X = X[~X.index.duplicated()]
    R = X.between_time('08:20', '13:29'); out = []
    for d, g in R.groupby(R.index.date):
        t = g.index; b = pd.Timestamp(f'{d} 08:20', tz=NY)
        need = [b, b + pd.Timedelta(minutes=4), b + pd.Timedelta(minutes=5), pd.Timestamp(f'{d} 13:29', tz=NY),
                pd.Timestamp(f'{d} 11:00', tz=NY), pd.Timestamp(f'{d} 11:04', tz=NY), pd.Timestamp(f'{d} 11:05', tz=NY)]
        if not all(x in t for x in need) or g.close.nunique() < 200: continue
        o, c, sp = g.open, g.close, g.spread
        mid = lambda s, k: s.loc[k] + sp.loc[k] / 2
        out.append(dict(day=pd.Timestamp(d),
                        M=(mid(c, need[1]) / mid(o, need[0]) - 1) * 1e4, P=(mid(c, need[5]) / mid(o, need[4]) - 1) * 1e4,
                        o_e=o.loc[need[2]], sp_e=sp.loc[need[2]], o_p=o.loc[need[6]], sp_p=sp.loc[need[6]],
                        c_x=c.loc[need[3]], sp_x=sp.loc[need[3]], rng=g.high.max() - g.low.min(),
                        path=g.loc[need[2]:need[3]][['high', 'low', 'close', 'spread']].values))
    return pd.DataFrame(out)


S = sessions(); S = S[S.day >= '2008-01-01'].reset_index(drop=True)
print('boundary: valid sessions', len(S), '| median |M|', round(S.M.abs().median(), 1), 'bp | median spread at 08:25 $', round(S.sp_e.median(), 3))
S['cut'] = S.M.abs().shift(1).rolling(250, min_periods=120).quantile(2 / 3)
S['pcut'] = S.P.abs().shift(1).rolling(250, min_periods=120).quantile(2 / 3)
S['adr'] = S.rng.shift(1).rolling(20, min_periods=20).median()
S['sub'] = pd.cut(S.day.dt.year, bins=[2007, 2011, 2015, 2019, 2023], labels=['08-11', '12-15', '16-19', '20-23'])


def trade(T, entry_o, entry_sp, d):
    long_ = (T.c_x - (entry_o + entry_sp)) - 0.10                       # $/oz: buy ask, sell bid
    short_ = (entry_o - (T.c_x + T.sp_x)) - 0.10                        # sell bid, buy ask
    usd = np.where(d > 0, long_, short_)
    return usd, usd / entry_o * 1e4


T = S[S.M.abs() > S.cut].copy(); d = np.sign(T.M).values
T['usd'], T['bp'] = trade(T, T.o_e, T.sp_e, d); T['gross'] = d * (T.c_x - T.o_e)
t_ = stats.ttest_1samp(T.usd, 0); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
rng = np.random.default_rng(167); sims = []
for _ in range(1000):
    f = rng.choice([-1, 1], len(T)); sims.append(trade(T, T.o_e, T.sp_e, f)[0].mean())
sub = T.groupby('sub', observed=True).usd.mean()
print(f"PRIMARY: trades {len(T)} | gross ${T.gross.mean():+.3f}/oz | net ${T.usd.mean():+.3f}/oz ({T.bp.mean():+.2f} bp), win {(T.usd > 0).mean():.0%}, one-sided p {p1:.4f} | placebo95 ${np.percentile(sims, 95):+.3f}")
print('  net $/oz by sub-period:', sub.round(3).to_dict())
print('  net $/oz by year:', T.groupby(T.day.dt.year).usd.mean().round(2).to_dict())
fu, _ = trade(T, T.o_e, T.sp_e, -d); print(f"  fade direction net ${fu.mean():+.3f}/oz")
# 08:30-release split (approximation, disclosed: payrolls + CPI dates, plus every Thursday for jobless claims)
rel = set(pd.to_datetime(pd.read_csv('data/external_macro/nfp_release_dates.csv').release_date)) | set(pd.to_datetime(pd.read_csv('data/external_macro/cpi_release_dates.csv').release_date))
isrel = T.day.isin(rel) | (T.day.dt.dayofweek == 3)
print(f"  08:30-release days net ${T.usd[isrel].mean():+.3f}/oz (n {isrel.sum()}) vs other days ${T.usd[~isrel].mean():+.3f}/oz (n {(~isrel).sum()})")
print(f"  PASS {bool(T.usd.mean() > 0 and p1 < .05 and (sub > 0).all() and T.usd.mean() > np.percentile(sims, 95))}")
# descriptive: ODM1-T-style trail (stop-first on bid-side highs/lows; spread charged at entry and exit)
tr = []
for r, dd in zip(T.itertuples(), d):
    if np.isnan(r.adr): tr.append(np.nan); continue
    R = 0.25 * r.adr; P = r.path; h, l, c, sp = P[:, 0], P[:, 1], P[:, 2], P[:, 3]
    e = r.o_e + (r.sp_e if dd > 0 else 0.0); stop = e - dd * R; best = e; x = None
    for i in range(len(c)):
        adv = l[i] if dd > 0 else h[i] + sp[i]
        if dd * (adv - stop) <= 0: x = stop; break
        px = c[i] if dd > 0 else c[i] + sp[i]
        if dd * (px - best) > 0: best = px
        stop = stop if dd * ((best - dd * R) - stop) <= 0 else best - dd * R
    if x is None: x = c[-1] + (sp[-1] if dd < 0 else 0.0)
    tr.append(dd * (x - e) - 0.10)
T['trail'] = tr
print(f"  descriptive ODM1-T-style trail: net ${np.nanmean(T.trail):+.3f}/oz, by sub-period {T.groupby('sub', observed=True).trail.mean().round(3).to_dict()}")
P = S[S.P.abs() > S.pcut].copy(); dp = np.sign(P.P).values
pu, _ = trade(P, P.o_p, P.sp_p, dp)
print(f"FALSIFICATION 11:00-11:04 -> 11:05-13:29: trades {len(P)}, net ${pu.mean():+.3f}/oz, by sub-period {pd.Series(pu, index=P.index).groupby(P['sub'], observed=True).mean().round(3).to_dict()}")
T.drop(columns=['path']).to_csv('reports/xau_comex_open_trades_v23_167.csv', index=False)
