"""v23.101 per reports/PREREG_FORCED_FLOW_MAP_V23_101.md: 6 fixed-clock windows x 3 horizons, two-era."""
import sys
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
sys.path.insert(0, 'scripts')
from two_era_rule_library import load

A, B = load()
# minute index: 09:30 = 0 ... 15:59 = 389
mi = lambda hh, mm: (hh - 9) * 60 + mm - 30
WIN = {'W1': (mi(9, 30), mi(9, 34), 'open'), 'W2': (mi(9, 59), mi(10, 4), 'close'), 'W3': (mi(11, 25), mi(11, 34), 'close'),
       'W4': (mi(13, 55), mi(14, 4), 'close'), 'W5': (mi(14, 55), mi(15, 4), 'close'), 'W6': (mi(15, 25), mi(15, 34), 'close')}
HOR = {'H1': 30, 'H2': 90, 'H3': None}


def rows(S, era):
    out = []
    for d in sorted(S):
        o, h, l, c = S[d]
        for w, (a, b, kind) in WIN.items():
            start = o[a] if kind == 'open' else c[a]
            M = (c[b] / start - 1) * 1e4; ent = b + 1; ep = o[ent]
            for hz, n in HOR.items():
                x = 389 if n is None else min(389, ent + n - 1)
                out.append(dict(day=d, era=era, w=w, hz=hz, M=M, fwd=(c[x] / ep - 1) * 1e4,
                                cost=0.942 if era == 'A' else 1.5 / ep * 1e4))
    return out


T = pd.DataFrame(rows(A, 'A') + rows(B, 'B'))
T['sub'] = pd.cut(T.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
res = []
for (w, hz), g in T.groupby(['w', 'hz']):
    g = g.sort_values('day').reset_index(drop=True)
    rho, p = stats.spearmanr(g.M, g.fwd)
    subs = g.groupby('sub', observed=True).apply(lambda x: stats.spearmanr(x.M, x.fwd)[0])
    q = g.M.abs().shift(1).rolling(250, min_periods=120).quantile(2 / 3)
    big = g[g.M.abs() > q].copy()
    big['net'] = np.sign(rho) * np.sign(big.M) * big.fwd - big.cost          # follow if rho>0, fade if rho<0
    tsub = big.groupby('sub', observed=True).net.mean()
    res.append(dict(w=w, hz=hz, rho=rho, p=p, **{f'r{k}': v for k, v in subs.round(3).items()}, same=bool((np.sign(subs) == np.sign(rho)).all()),
                    trade=('follow' if rho > 0 else 'fade'), net=big.net.mean(), n=len(big), **{f't{k}': v for k, v in tsub.round(2).items()},
                    tr_all=bool((tsub > 0).all())))
R = pd.DataFrame(res); R['holm'] = multipletests(R.p, method='holm')[1]
R['PASS'] = R.same & (R.holm < .05) & R.tr_all
pd.set_option('display.width', 260); pd.set_option('display.max_columns', 30)
print(R.round(4).to_string(index=False))
print('\nPASS:', R[R.PASS][['w', 'hz', 'trade']].values.tolist())
R.to_csv('reports/forced_flow_map.csv', index=False)
