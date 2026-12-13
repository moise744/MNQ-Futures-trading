"""v23.165 per reports/PREREG_STOCK_RELATIVE_OPEN_V23_165.md. Usage: python scripts/stock_relative_open.py [S2]  (S2 = one-shot 2026 check, only after a discovery PASS)."""
import glob, os, pickle, sys
import numpy as np, pandas as pd
from scipy import stats
NY = 'America/New_York'; S2 = len(sys.argv) > 1 and sys.argv[1] == 'S2'
NAMES = sorted(d[:-5] for d in os.listdir('data/dukascopy_index') if d.endswith('USUSD'))


def points(X, o, c):
    """per-day 09:30 open, 09:34 close, 09:35 open, 15:59 close (nearest bar within 3 min) and distinct RTH closes."""
    R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]; out = {}
    for d, g in R.groupby(R.index.date):
        t = g.index; base = pd.Timestamp(f'{d} 09:30', tz=NY)
        def op(m):
            i = t.searchsorted(base + pd.Timedelta(minutes=m)); return g[o].iloc[i] if i < len(t) and t[i] - base - pd.Timedelta(minutes=m) <= pd.Timedelta(minutes=3) else np.nan
        def cl(m):
            i = t.searchsorted(base + pd.Timedelta(minutes=m), side='right') - 1; return g[c].iloc[i] if i >= 0 and base + pd.Timedelta(minutes=m) - t[i] <= pd.Timedelta(minutes=3) else np.nan
        out[pd.Timestamp(d)] = (op(0), cl(4), op(5), cl(389), g[c].nunique())
    return pd.DataFrame(out, index=['o0', 'c4', 'o5', 'c389', 'nd']).T


def stock(n):
    tag = 'S2' if S2 else 'disc'; cf = f'reports/_intraday_cache/xso_{tag}_{n}.pkl'
    if os.path.exists(cf): return pickle.load(open(cf, 'rb'))
    rows = []
    for f in sorted(glob.glob(f'data/dukascopy_index/{n}USUSD/*.pkl')):
        dd = f[-14:-4]
        if (dd < '2026-01-01') or S2: rows += pickle.load(open(f, 'rb'))
    X = pd.DataFrame(rows, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts'); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
    P = points(X[~X.index.duplicated()].sort_index(), 'o', 'c'); pickle.dump(P, open(cf, 'wb')); return P


C = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))
MX = pd.concat([C['old'], C['new']]) if S2 else C['old']; MX = MX[~MX.index.duplicated()].sort_index()
MP = points(MX[MX.index >= '2025-01-01'] if S2 else MX, 'open', 'close')
mrel = (MP.c4 / MP.o0 - 1) * 1e4; mfwd = (MP.c389 / MP.o5 - 1) * 1e4
rows = []
for n in NAMES:
    P = stock(n); P = P[(P.nd >= 50)].dropna()
    s_rel = (P.c4 / P.o0 - 1) * 1e4; s_fwd = (P.c389 / P.o5 - 1) * 1e4
    E = pd.DataFrame({'rel': s_rel - mrel.reindex(P.index), 'fwd': s_fwd - mfwd.reindex(P.index), 'out': s_fwd}).dropna()
    E['cut'] = E.rel.abs().shift(1).rolling(250, min_periods=120).quantile(2 / 3)
    if n == 'AAPL': print('boundary AAPL first valid day', P.index[0].date(), P.iloc[0][['o0', 'c4', 'o5', 'c389']].round(2).to_dict(), '| sessions', len(P))
    T = E[E.rel.abs() > E.cut]
    for d, r in T.iterrows(): rows.append(dict(day=d, name=n, s=np.sign(r.rel), rel_fwd=r.fwd, out=r.out))
T = pd.DataFrame(rows)
if S2:
    T = T[(T.day >= '2026-01-01') & ~T.day.between('2026-03-10', '2026-03-20')]
T['net'] = T.s * T.rel_fwd - 3.0; T['net6'] = T.s * T.rel_fwd - 6.0; T['outright'] = T.s * T.out - 2.0
Dd = T.groupby('day').net.mean()
if S2:
    print(f"S2 2026 one-shot: trades {len(T)} on {len(Dd)} days, daily-mean net {Dd.mean():+.2f} bp, win days {(Dd > 0).mean():.0%} -> PASS {bool(Dd.mean() > 0)}"); raise SystemExit
T = T[T.day <= '2025-12-31']; Dd = T.groupby('day').net.mean()
h = pd.Series(np.where(Dd.index.year <= 2022, '20-22', '23-25'), index=Dd.index)
t_ = stats.ttest_1samp(Dd, 0); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
rng = np.random.default_rng(165); sims = []
for _ in range(1000):
    sg = rng.choice([-1, 1], len(T)); sims.append(((sg * T.rel_fwd - 3.0).groupby(T.day.values).mean()).mean())
hm = Dd.groupby(h).mean()
print(f"trades {len(T)} on {len(Dd)} days ({len(T) / len(Dd):.1f} per day) | daily-mean net {Dd.mean():+.2f} bp, one-sided p {p1:.4f} | halves {hm.round(2).to_dict()} | placebo95 {np.percentile(sims, 95):+.2f}")
print(f"PASS {bool(Dd.mean() > 0 and p1 < .05 and (hm > 0).all() and Dd.mean() > np.percentile(sims, 95))}")
print('by year:', Dd.groupby(Dd.index.year).mean().round(2).to_dict())
print('per trade: net', round(T.net.mean(), 2), 'win', f"{(T.net > 0).mean():.0%}", '| 6 bp stress daily mean', round(T.groupby('day').net6.mean().mean(), 2), '| outright (no hedge, 2 bp) daily mean', round(T.groupby('day').outright.mean().mean(), 2))
print('per stock (net bp, n):', {k: (round(v.mean(), 1), len(v)) for k, v in T.groupby('name').net})
print('fade (descriptive): daily mean', round((-T.s * T.rel_fwd - 3.0).groupby(T.day).mean().mean(), 2))
T.to_csv('reports/xso_trades_v23_165.csv', index=False)
