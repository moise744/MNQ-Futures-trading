"""v23.114 per reports/PREREG_RELATIVE_GAP_TWO_ERA_V23_114.md. Usage: python scripts/relative_gap_two_era.py B   (era A only after the NQES1 era test)."""
import glob, pickle, sys
import numpy as np, pandas as pd
from scipy import stats
NY = 'America/New_York'
ERA = sys.argv[1]


def cfd(sym, lo, hi):
    Xs = []
    for f in sorted(glob.glob(f'data/dukascopy_index/{sym}/*.pkl')):
        if lo <= f[-14:-4] <= hi: Xs += pickle.load(open(f, 'rb'))
    X = pd.DataFrame(Xs, columns=['ts', 'open', 'high', 'low', 'close', 'v']).set_index('ts').sort_index()
    X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY); return X[~X.index.duplicated()]


if ERA == 'B':
    NQ = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))['old']; NQ = NQ[~NQ.index.duplicated()].sort_index()
    SP = cfd('USA500IDXUSD', '2020-01-01', '2025-12-31'); fixed = None
else:
    NQ = cfd('USATECHIDXUSD', '2012-01-01', '2019-12-31'); SP = cfd('USA500IDXUSD', '2012-01-01', '2019-12-31'); fixed = 0.942


def getter(X):
    idx, O, C = X.index, X.open.values, X.close.values
    def at(day, hhmm, kind):
        ts = pd.Timestamp(f'{day} {hhmm}', tz=NY)
        if kind == 'close':
            i = idx.searchsorted(ts, side='right') - 1; return C[i] if i >= 0 and ts - idx[i] <= pd.Timedelta(minutes=3) else np.nan
        i = idx.searchsorted(ts, side='left'); return O[i] if i < len(idx) and idx[i] - ts <= pd.Timedelta(minutes=3) else np.nan
    return at


nq, sp = getter(NQ), getter(SP)
rth = NQ.between_time('09:30', '15:59'); cnt = rth.groupby(rth.index.date).size()
days = [d for d in sorted(cnt.index) if cnt[d] >= 380]
rows = []
for d0, d in zip(days[:-1], days[1:]):
    if (pd.Timestamp(d) - pd.Timestamp(d0)).days > 4: continue          # skip gaps over long breaks / missing data
    if ERA == 'B' and d0.year != d.year: continue                         # MNQ corpus is roll-adjusted per year
    v = [nq(d0, '15:59', 'close'), nq(d, '09:30', 'open'), nq(d, '09:31', 'open'), nq(d, '15:59', 'close'),
         sp(d0, '15:59', 'close'), sp(d, '09:30', 'open'), sp(d, '09:31', 'open'), sp(d, '15:59', 'close')]
    if np.isnan(v).any(): continue
    G = ((v[1] / v[0]) - (v[5] / v[4])) * 1e4
    spread = ((v[3] / v[2]) - (v[7] / v[6])) * 1e4
    cost = (fixed if fixed else 1.5 / v[2] * 1e4) + 1.0
    rows.append(dict(day=pd.Timestamp(d), G=G, spread=spread, cost=cost))
T = pd.DataFrame(rows)
# boundary check: G computed by hand for the first row
r0 = T.iloc[0]; print('first row', r0.day.date(), 'G', round(r0.G, 2), 'spread', round(r0.spread, 2))
cut = T.G.abs().shift(1).rolling(250, min_periods=120).quantile(2 / 3)
X = T[T.G.abs() > cut].copy(); X['net'] = -np.sign(X.G) * X.spread - X.cost
sub = lambda D: pd.cut(D.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
T['sub'] = sub(T); X['sub'] = sub(X)
rho, p = stats.spearmanr(T.G, T.spread); p1 = p / 2 if rho < 0 else 1 - p / 2
sr = T.groupby('sub', observed=True).apply(lambda g: stats.spearmanr(g.G, g.spread)[0]).round(3).to_dict()
th = X.groupby('sub', observed=True).net.mean().round(2).to_dict()
rng = np.random.default_rng(114); sims = [(rng.choice([-1, 1], len(X)) * X.spread - X.cost).mean() for _ in range(1000)]
print(f"ERA {ERA}: sessions {len(T)} trades {len(X)} | rho {rho:+.4f} one-sided p {p1:.4f} | rho by sub {sr}")
print(f"fade trade net {X.net.mean():+.2f} bp (gross {X.net.mean() + X.cost.mean():+.2f}) win {(X.net > 0).mean():.0%} | net by sub {th} | placebo95 {np.percentile(sims, 95):+.2f}")
print('by year', X.groupby(X.day.dt.year).net.mean().round(2).to_dict())
print('ERA-INTERIM OK' if all(v < 0 for v in sr.values()) and all(v > 0 for v in th.values()) else 'ERA FAILS -> family NULL')
