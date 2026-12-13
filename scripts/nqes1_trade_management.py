"""v23.163 per reports/PREREG_NQES1_TRADE_MANAGEMENT_V23_163.md."""
import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
NY = 'America/New_York'


def cfd(sym, lo, hi):
    X = []
    for f in sorted(glob.glob(f'data/dukascopy_index/{sym}/*.pkl')):
        if lo <= f[-14:-4] <= hi: X += pickle.load(open(f, 'rb'))
    X = pd.DataFrame(X, columns=['ts', 'open', 'high', 'low', 'close', 'v']).set_index('ts').sort_index()
    X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY); return X[~X.index.duplicated()]


def sessions(NQ, SP, era):
    a = NQ.between_time('09:30', '15:59'); a = a[a.index.dayofweek < 5]
    b = SP.between_time('09:30', '15:59'); b = b[b.index.dayofweek < 5]
    ga, gb = dict(list(a.groupby(a.index.date))), dict(list(b.groupby(b.index.date)))
    out = []
    for d in sorted(ga):
        A_, B_ = ga[d], gb.get(d)
        if B_ is None or len(A_) < 380: continue
        if era == 'A' and (A_.close.nunique() < 50 or B_.close.nunique() < 50): continue
        mi = pd.date_range(pd.Timestamp(f'{d} 09:30', tz=NY), periods=390, freq='min')
        A2, B2 = A_.reindex(mi), B_.reindex(mi)
        if A2.open.iloc[[0, 5]].isna().any() or B2.open.iloc[[0, 5]].isna().any():
            A2 = A_.reindex(mi, method='bfill', tolerance=pd.Timedelta(minutes=3)); B2 = B_.reindex(mi, method='bfill', tolerance=pd.Timedelta(minutes=3))
        ca, cb = A2.close.ffill(limit=3).values, B2.close.ffill(limit=3).values
        oa, ob = A2.open.values, B2.open.values
        if np.isnan([oa[0], ca[4], oa[5], ca[389], ob[0], cb[4], ob[5], cb[389]]).any(): continue
        oa = np.where(np.isnan(oa), ca, oa); ob = np.where(np.isnan(ob), cb, ob)
        R = (ca[4] / oa[0] - 1) * 1e4 - (cb[4] / ob[0] - 1) * 1e4
        Sc = (ca[5:] / oa[5] - 1) * 1e4 - (cb[5:] / ob[5] - 1) * 1e4             # closes 09:35..15:59
        So = (oa[5:] / oa[5] - 1) * 1e4 - (ob[5:] / ob[5] - 1) * 1e4             # opens  09:35..15:59
        if np.isnan(Sc).any(): Sc = pd.Series(Sc).ffill().values; So = np.where(np.isnan(So), Sc, So)
        cost = 1.942 if era == 'A' else 1.5 / oa[5] * 1e4 + 1.0
        out.append(dict(day=pd.Timestamp(d), R=R, Sc=Sc, So=So, rng=np.nanmax(Sc) - np.nanmin(Sc), cost=cost))
    return out


def manage(Sc, So, U, v):
    n = len(Sc)
    if v == 'V0': return Sc[-1]
    k = {'V1': None, 'V2': 1, 'V3': 1.5, 'V4': 2, 'V5': 1}[v]
    stop = -U if v != 'V3' and v != 'V4' else -k * U
    best = 0.0; be = False
    for i in range(n - 1):
        c = Sc[i]
        if c <= stop: return So[i + 1]                                          # exit at the next minute's open
        best = max(best, c)
        if v in ('V2', 'V3', 'V4'): stop = max(stop, best - k * U)
        elif v == 'V5':
            if best >= U: be = True
            if be: stop = max(stop, 0.0, best - U)
    return Sc[-1]


def run(era, NQ, SP):
    T = sessions(NQ, SP, era); D = pd.DataFrame([{k: t[k] for k in ('day', 'R', 'rng', 'cost')} for t in T])
    D['cut'] = D.R.abs().shift(1).rolling(250, min_periods=120).quantile(2 / 3)
    D['U'] = 0.25 * D.rng.shift(1).rolling(20, min_periods=10).median()
    rows = []
    for t, r in zip(T, D.itertuples()):
        if not (abs(r.R) > r.cut) or np.isnan(r.U): continue
        s = np.sign(r.R); row = dict(day=r.day, era=era)
        for v in ('V0', 'V1', 'V2', 'V3', 'V4', 'V5'): row[v] = manage(s * t['Sc'], s * t['So'], r.U, v) - r.cost
        rows.append(row)
    return pd.DataFrame(rows)


A = run('A', cfd('USATECHIDXUSD', '2012-01-01', '2019-12-31'), cfd('USA500IDXUSD', '2012-01-01', '2019-12-31'))
C = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))['old']; C = C[~C.index.duplicated()].sort_index()
B = run('B', C, cfd('USA500IDXUSD', '2019-01-01', '2025-12-31')); B = B[(B.day >= '2020-01-01') & (B.day <= '2025-12-31')]
V = ['V0', 'V1', 'V2', 'V3', 'V4', 'V5']
for name, E in (('A 2012-19', A), ('B 2020-25', B)):
    print(f"era {name}: trades {len(E)}")
    for v in V:
        x = E[v]; print(f"  {v}: mean {x.mean():+.2f} bp  Sharpe {x.mean() / x.std():.3f}  win {(x > 0).mean():.0%}  worst {x.min():+.1f}  sd {x.std():.1f}")
pick = max(V[1:], key=lambda v: A[v].mean() / A[v].std())
xb = B[pick]; t_ = stats.ttest_1samp(xb, 0); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
sb, s0 = xb.mean() / xb.std(), B.V0.mean() / B.V0.std()
print(f"\nSELECTED on era A: {pick} | era B Sharpe {sb:.3f} vs V0 {s0:.3f} | era B mean {xb.mean():+.2f} bp, one-sided p {p1:.4f} -> PASS {bool(sb > s0 and xb.mean() > 0 and p1 < .05)}")
for E in (A, B): E['sub'] = pd.cut(E.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
print('by sub-period (mean bp):'); print(pd.concat([A, B]).groupby('sub', observed=True)[V].mean().round(2).to_string())
pd.concat([A, B]).to_csv('reports/nqes1_trade_management_v23_163.csv', index=False)
