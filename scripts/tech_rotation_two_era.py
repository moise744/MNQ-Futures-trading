"""v23.121 per reports/PREREG_TECH_ROTATION_STATE_TWO_ERA_V23_121.md."""
import glob, pickle
import sys
import numpy as np, pandas as pd
FIX = "--fix" in sys.argv
from scipy import stats
from statsmodels.stats.multitest import multipletests
NY = 'America/New_York'


def cfd(sym, lo, hi):
    X = []
    for f in sorted(glob.glob(f'data/dukascopy_index/{sym}/*.pkl')):
        if lo <= f[-14:-4] <= hi: X += pickle.load(open(f, 'rb'))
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


def era_table(NQ, SP, era):
    nq, sp = getter(NQ), getter(SP)
    rth = NQ.between_time('09:30', '15:59'); rth = rth[rth.index.dayofweek < 5]; cnt = rth.groupby(rth.index.date).size()
    srth = SP.between_time('09:30', '15:59'); VALID50 = (rth.groupby(rth.index.date).close.nunique() >= 50) & (srth.groupby(srth.index.date).close.nunique().reindex(cnt.index).fillna(0) >= 50)
    if FIX: cnt = cnt[VALID50.reindex(cnt.index).fillna(False)]
    rows = []
    for d in [d for d in sorted(cnt.index) if cnt[d] >= 380]:
        v = [nq(d, '09:30', 'open'), nq(d, '15:59', 'close'), sp(d, '09:30', 'open'), sp(d, '15:59', 'close')]
        if np.isnan(v).any(): continue
        rows.append(dict(day=pd.Timestamp(d), nqo=v[0], nqc=v[1], spo=v[2], spc=v[3]))
    T = pd.DataFrame(rows)
    T['spread'] = ((T.nqc / T.nqo) - (T.spc / T.spo)) * 1e4
    for k in (1, 20):
        q = (np.log(T.nqc / T.nqc.shift(k)) - np.log(T.spc / T.spc.shift(k))) * 1e4
        if era == 'B': q[T.day.dt.year != T.day.shift(k).dt.year] = np.nan           # per-year roll adjustment
        T[f'Q{k}'] = q.shift(1)                                                        # known at the prior close
    T['cost'] = 1.942 if era == 'A' else 1.5 / T.nqo * 1e4 + 1.0
    T['era'] = era; return T


A = era_table(cfd('USATECHIDXUSD', '2012-01-01', '2019-12-31'), cfd('USA500IDXUSD', '2012-01-01', '2019-12-31'), 'A')
M = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))['old']; M = M[~M.index.duplicated()].sort_index()
B = era_table(M, cfd('USA500IDXUSD', '2020-01-01', '2025-12-31'), 'B')
print('sessions A', len(A), 'B', len(B), '| boundary: A first Q1', round(A.Q1.dropna().iloc[0], 2))
SIGN = {'T1': ('Q1', -1), 'T2': ('Q20', +1)}
rng = np.random.default_rng(121); P, res = {}, {}
for tname, (col, sg) in SIGN.items():
    parts = []
    for T in (A, B):
        D = T.dropna(subset=[col]).copy()
        hi = D[col].shift(1).rolling(250, min_periods=120).quantile(2 / 3); lo = D[col].shift(1).rolling(250, min_periods=120).quantile(1 / 3)
        D['side'] = np.where(D[col] > hi, sg, np.where(D[col] < lo, -sg, 0)); parts.append(D)
    D = pd.concat(parts); D['sub'] = pd.cut(D.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
    rho, p = stats.spearmanr(D[col], D.spread); P[tname] = p / 2 if np.sign(rho) == sg else 1 - p / 2
    sr = D.groupby('sub', observed=True).apply(lambda g: stats.spearmanr(g[col], g.spread)[0]).round(3)
    X = D[D.side != 0].copy(); X['net'] = X.side * X.spread - X.cost
    sims = [(rng.choice([-1, 1], len(X)) * X.spread - X.cost).mean() for _ in range(1000)]
    tn = X.groupby('sub', observed=True).net.mean().round(2)
    res[tname] = bool((np.sign(sr) == sg).all() and (tn > 0).all() and X.net.mean() > np.percentile(sims, 95))
    print(f"{tname} ({col}, predicted sign {sg:+d}): rho {rho:+.4f} | by sub {sr.to_dict()} | trade n {len(X)} net {X.net.mean():+.2f} bp | by sub {tn.to_dict()} | placebo95 {np.percentile(sims, 95):+.2f}")
    X[['day', 'era', 'net']].to_csv(f'reports/tech_rotation_{tname}_trades.csv', index=False)
for t, h in zip(P, multipletests(list(P.values()), method='holm')[1]): print(f"  {t}: Holm {h:.4f} PASS {res[t] and h < .05}")
