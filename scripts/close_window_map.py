"""v23.109 per reports/PREREG_CLOSE_WINDOW_MAP_V23_109.md."""
import pickle, sys
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
sys.path.insert(0, 'scripts')
from two_era_rule_library import load

mi = lambda hh, mm: (hh - 9) * 60 + mm - 30
A, B = load()
TESTS = {'C1': (mi(15, 49), mi(15, 54), mi(15, 55), 389), 'C2': (mi(15, 44), mi(15, 49), mi(15, 50), 389),
         'C3': (mi(15, 29), mi(15, 49), mi(15, 50), 389)}          # (signal start close index, signal end close index, entry open index, exit close index)
rng = np.random.default_rng(109)


def finish(D, cost_fn, halves_key, follow=True):
    D = D.sort_values('day').reset_index(drop=True)
    cut = D.M.abs().shift(1).rolling(250, min_periods=120).quantile(2 / 3)
    X = D[D.M.abs() > cut].copy()
    sg = np.sign(X.M) * (1 if follow else -1)
    X['gross'] = sg * X.fwd; X['net'] = X.gross - cost_fn(X)
    rho, p = stats.spearmanr(D.M, D.fwd)
    sr = D.groupby(halves_key).apply(lambda g: stats.spearmanr(g.M, g.fwd)[0])
    sims = [((rng.choice([-1, 1], len(X)) * X.fwd) - cost_fn(X)).mean() for _ in range(1000)]
    return X, rho, p, sr, np.percentile(sims, 95)


res = {}
rows = []
for era, S in (('A', A), ('B', B)):
    for d in sorted(S):
        o, h, l, c = S[d]
        for k, (s0, s1, e, x) in TESTS.items():
            rows.append(dict(k=k, day=d, era=era, M=(c[s1] / c[s0] - 1) * 1e4, ep=o[e], fwd=(c[x] / o[e] - 1) * 1e4))
R = pd.DataFrame(rows); R['sub'] = pd.cut(R.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
cost = lambda X: np.where(X.era == 'A', 0.942, 1.5 / X.ep * 1e4)
for k in TESTS:
    D = R[R.k == k]
    parts = [finish(g, cost, 'sub') for _, g in D.groupby('era')]           # causal cut-offs within each era
    X = pd.concat([p[0] for p in parts]); rho, p = stats.spearmanr(D.M, D.fwd)
    sr = D.groupby('sub', observed=True).apply(lambda g: stats.spearmanr(g.M, g.fwd)[0])
    tsub = X.groupby('sub', observed=True).net.mean(); p1 = p / 2
    res[k] = dict(p1=p1, ok=bool((np.sign(sr) == np.sign(rho)).all() and (tsub > 0).all()))
    print(f"{k}: rho {rho:+.4f} p {p:.4f} | by sub {sr.round(3).to_dict()} | follow trade n {len(X)} gross {X.gross.mean():+.2f} bp net {X.net.mean():+.2f} | net by sub {tsub.round(2).to_dict()}")
h = multipletests([res[k]['p1'] for k in TESTS], method='holm')[1]
for k, hp in zip(TESTS, h): print(f"   {k}: Holm {hp:.4f} PASS {res[k]['ok'] and hp < .05}")

# C4/C5 era B 24h
X24 = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))['old']; X24 = X24[~X24.index.duplicated()].sort_index()
idx = X24.index; O, C = X24.open.values, X24.close.values
def at(day, hhmm, kind):
    ts = pd.Timestamp(f'{day.date()} {hhmm}', tz='America/New_York')
    if kind == 'close':
        i = idx.searchsorted(ts, side='right') - 1; return C[i] if i >= 0 and ts - idx[i] <= pd.Timedelta(minutes=10) else np.nan
    i = idx.searchsorted(ts, side='left'); return O[i] if i < len(idx) and idx[i] - ts <= pd.Timedelta(minutes=10) else np.nan
rows = []
for d in sorted(B):
    s0, s1, e = at(d, '15:49', 'close'), at(d, '15:59', 'close'), at(d, '16:00', 'open')
    x14, x59 = at(d, '16:14', 'close'), at(d, '16:59', 'close')
    if np.isnan([s0, s1, e, x14, x59]).any(): continue
    for k, x in (('C4', x14), ('C5', x59)):
        rows.append(dict(k=k, day=d, era='B', M=(s1 / s0 - 1) * 1e4, ep=e, fwd=(x / e - 1) * 1e4))
R2 = pd.DataFrame(rows); R2['half'] = np.where(R2.day.dt.year <= 2022, '20-22', '23-25')
res2 = {}
for k in ('C4', 'C5'):
    D = R2[R2.k == k]
    X, rho, p, sr, pl = finish(D, lambda X: 2.0 / X.ep * 1e4, 'half', follow=False)
    th = X.groupby('half').net.mean(); p1 = p / 2 if rho < 0 else 1 - p / 2
    res2[k] = dict(p1=p1, ok=bool((sr < 0).all() and (th > 0).all() and X.net.mean() > pl))
    print(f"{k}: rho {rho:+.4f} | halves {sr.round(3).to_dict()} | fade n {len(X)} gross {X.gross.mean():+.2f} bp net {X.net.mean():+.2f} | net halves {th.round(2).to_dict()} | placebo95 {pl:+.2f}")
h2 = multipletests([res2[k]['p1'] for k in res2], method='holm')[1]
for k, hp in zip(res2, h2): print(f"   {k}: Holm {hp:.4f} PASS {res2[k]['ok'] and hp < .05}")
