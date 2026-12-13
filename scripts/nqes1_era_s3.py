"""v23.113 one-shot per reports/PREREG_NQES1_ERA_S3_V23_113.md: frozen NQES1 on 2012-2019 (USATECH CFD vs USA500 CFD)."""
import glob, pickle
import sys
import numpy as np, pandas as pd
FIX = "--fix" in sys.argv
from scipy import stats
NY = 'America/New_York'


def cfd(sym):
    X = []
    for f in sorted(glob.glob(f'data/dukascopy_index/{sym}/*.pkl')):
        if '2012-01-01' <= f[-14:-4] <= '2019-12-31': X += pickle.load(open(f, 'rb'))
    X = pd.DataFrame(X, columns=['ts', 'open', 'high', 'low', 'close', 'v']).set_index('ts').sort_index()
    X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY); return X[~X.index.duplicated()]


def getter(X):
    idx, O, C = X.index, X.open.values, X.close.values
    def at(day, hhmm, kind):
        ts = pd.Timestamp(f'{day} {hhmm}', tz=NY)
        if kind == 'close':
            i = idx.searchsorted(ts, side='right') - 1; return C[i] if i >= 0 and ts - idx[i] <= pd.Timedelta(minutes=3) else np.nan
        i = idx.searchsorted(ts, side='left'); return O[i] if i < len(idx) and idx[i] - ts <= pd.Timedelta(minutes=3) else np.nan
    return at


NQ, SP = cfd('USATECHIDXUSD'), cfd('USA500IDXUSD')
nq, sp = getter(NQ), getter(SP)
rth = NQ.between_time('09:30', '15:59'); rth = rth[rth.index.dayofweek < 5]; cnt = rth.groupby(rth.index.date).size()
srth = SP.between_time('09:30', '15:59'); VALID50 = (rth.groupby(rth.index.date).close.nunique() >= 50) & (srth.groupby(srth.index.date).close.nunique().reindex(cnt.index).fillna(0) >= 50)
if FIX: cnt = cnt[VALID50.reindex(cnt.index).fillna(False)]
rows = []
for d in [d for d in sorted(cnt.index) if cnt[d] >= 380]:
    v = [nq(d, '09:30', 'open'), nq(d, '09:34', 'close'), nq(d, '09:35', 'open'), nq(d, '15:59', 'close'),
         sp(d, '09:30', 'open'), sp(d, '09:34', 'close'), sp(d, '09:35', 'open'), sp(d, '15:59', 'close')]
    if np.isnan(v).any(): continue
    rn, rs = (v[1] / v[0] - 1) * 1e4, (v[5] / v[4] - 1) * 1e4
    rows.append(dict(day=pd.Timestamp(d), R=rn - rs, spread=(v[3] / v[2] - 1) * 1e4 - (v[7] / v[6] - 1) * 1e4))
T = pd.DataFrame(rows)
cut = T.R.abs().shift(1).rolling(250, min_periods=120).quantile(2 / 3)       # frozen: causal top tercile, prior 250 sessions
X = T[T.R.abs() > cut].copy(); X['net'] = np.sign(X.R) * X.spread - (0.942 + 1.0)
t_ = stats.ttest_1samp(X.net, 0); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
rng = np.random.default_rng(113); sims = [(rng.choice([-1, 1], len(X)) * X.spread - 1.942).mean() for _ in range(1000)]
print(f"sessions {len(T)} trades {len(X)} | first session {T.day.iloc[0].date()} last {T.day.iloc[-1].date()}")
print(f"ONE-SHOT: net {X.net.mean():+.2f} bp (gross {X.net.mean() + 1.942:+.2f}) win {(X.net > 0).mean():.0%} one-sided p {p1:.4f} -> PASS {bool(X.net.mean() > 0 and p1 < .05)}")
print(f"reported, not gates: rho {stats.spearmanr(T.R, T.spread)[0]:+.3f} | 2012-15 {X[X.day.dt.year <= 2015].net.mean():+.2f} / 2016-19 {X[X.day.dt.year >= 2016].net.mean():+.2f} | placebo95 {np.percentile(sims, 95):+.2f}")
print('by year', X.groupby(X.day.dt.year).net.mean().round(2).to_dict())
X.to_csv('reports/nqes1_era_s3_trades.csv', index=False)
