"""v23.112 per reports/PREREG_NQ_ES_RELATIVE_OPEN_V23_112.md. Usage: python scripts/nq_es_relative_open.py [S2]"""
import glob, pickle, sys
import numpy as np, pandas as pd
from scipy import stats
NY = 'America/New_York'
S2 = len(sys.argv) > 1 and sys.argv[1] == 'S2'
C = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))
NQ = pd.concat([C['old'][C['old'].index >= '2025-01-01'], C['new']]) if S2 else C['old']
NQ = NQ[~NQ.index.duplicated()].sort_index()
lo, hi = ('2025-01-01', '2026-05-31') if S2 else ('2019-01-01', '2025-12-31')
Xs = []
for f in sorted(glob.glob('data/dukascopy_index/USA500IDXUSD/*.pkl')):
    if lo <= f[-14:-4] <= hi: Xs += pickle.load(open(f, 'rb'))
SP = pd.DataFrame(Xs, columns=['ts', 'open', 'high', 'low', 'close', 'v']).set_index('ts').sort_index()
SP.index = pd.to_datetime(SP.index, utc=True).tz_convert(NY); SP = SP[~SP.index.duplicated()]


def getter(X):
    idx, O, Cc = X.index, X.open.values, X.close.values
    def at(day, hhmm, kind):
        ts = pd.Timestamp(f'{day} {hhmm}', tz=NY)
        if kind == 'close':
            i = idx.searchsorted(ts, side='right') - 1; return Cc[i] if i >= 0 and ts - idx[i] <= pd.Timedelta(minutes=3) else np.nan
        i = idx.searchsorted(ts, side='left'); return O[i] if i < len(idx) and idx[i] - ts <= pd.Timedelta(minutes=3) else np.nan
    return at


nq, sp = getter(NQ), getter(SP)
rth = NQ.between_time('09:30', '15:59'); cnt = rth.groupby(rth.index.date).size()
rows = []
for d in [d for d in sorted(cnt.index) if cnt[d] >= 380]:
    v = [nq(d, '09:30', 'open'), nq(d, '09:34', 'close'), nq(d, '09:35', 'open'), nq(d, '15:59', 'close'),
         sp(d, '09:30', 'open'), sp(d, '09:34', 'close'), sp(d, '09:35', 'open'), sp(d, '15:59', 'close')]
    if np.isnan(v).any(): continue
    if S2 and '2026-03-10' <= str(d) <= '2026-03-20': continue
    rn, rs = (v[1] / v[0] - 1) * 1e4, (v[5] / v[4] - 1) * 1e4
    fn, fs = (v[3] / v[2] - 1) * 1e4, (v[7] / v[6] - 1) * 1e4
    rows.append(dict(day=pd.Timestamp(d), R=rn - rs, spread=fn - fs, nq_fwd=fn, cost=1.5 / v[2] * 1e4 + 1.0, M=rn))
T = pd.DataFrame(rows)
cut = T.R.abs().shift(1).rolling(250, min_periods=120).quantile(2 / 3)
X = T[T.R.abs() > cut].copy(); X['net'] = np.sign(X.R) * X.spread - X.cost
if S2:
    S = T[T.day >= '2026-01-01']; Xs2 = X[X.day >= '2026-01-01']
    print(f"S2 2026: trades {len(Xs2)} net {Xs2.net.mean():+.2f} bp, win {(Xs2.net > 0).mean():.0%}, rho {stats.spearmanr(S.R, S.spread)[0]:+.3f} -> PASS {bool(Xs2.net.mean() > 0)}")
    raise SystemExit
T = T[T.day >= '2020-01-01']; X = X[X.day >= '2020-01-01']
T['half'] = np.where(T.day.dt.year <= 2022, '20-22', '23-25'); X['half'] = np.where(X.day.dt.year <= 2022, '20-22', '23-25')
rho, p = stats.spearmanr(T.R, T.spread); p1 = p / 2 if rho > 0 else 1 - p / 2
hr = T.groupby('half').apply(lambda g: stats.spearmanr(g.R, g.spread)[0]).round(3).to_dict()
rng = np.random.default_rng(112); sims = [(rng.choice([-1, 1], len(X)) * X.spread - X.cost).mean() for _ in range(1000)]
th = X.groupby('half').net.mean()
print(f"sessions {len(T)} trades {len(X)} | rho {rho:+.4f} one-sided p {p1:.4f} halves {hr}")
print(f"pair trade net {X.net.mean():+.2f} bp (gross {X.net.mean() + X.cost.mean():+.2f}, cost {X.cost.mean():.2f}) | halves {th.round(2).to_dict()} | win {(X.net > 0).mean():.0%} | placebo95 {np.percentile(sims, 95):+.2f}")
print(f"by year: {X.groupby(X.day.dt.year).net.mean().round(2).to_dict()}")
print(f"spread sd per trade {X.spread.std():.1f} bp vs Nasdaq leg alone {X.nq_fwd.std():.1f} bp")
ok = rho > 0 and all(v > 0 for v in hr.values()) and p1 < .05 and (th > 0).all() and X.net.mean() > np.percentile(sims, 95)
print('PASS', bool(ok))
odm = pd.read_csv('reports/odm1_trades.csv', parse_dates=['day']); odm = odm[odm.era == 'B'].set_index('day').net
J = pd.DataFrame({'pair': X.set_index('day').net, 'odm': odm}).reindex(pd.bdate_range('2020-01-02', '2025-12-31')).fillna(0)
print('daily correlation with ODM1:', round(J.corr().iloc[0, 1], 3))
