"""FOMC whipsaw two-era discovery, per reports/PREREG_FOMC_WHIPSAW_TWO_ERA_V23_59.md."""
import glob, pickle, sys
sys.path.insert(0, '.')
import numpy as np, pandas as pd
from scipy import stats
NY = 'America/New_York'
F = pd.to_datetime(pd.read_csv('data/external_macro/fomc_meeting_dates.csv').fomc_statement_date)
X = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
cfd = X[~X.index.duplicated()].c
from scripts.wsgta_method_backtest import load
M = load()['old']; mnq = M[~M.index.duplicated()].sort_index().close
def rows(series, d0, d1, cost_bp=None, cost_pt=None):
    out = []
    for d in F[(F >= d0) & (F <= d1)]:
        g = lambda hm: series.get(pd.Timestamp(f'{d.date()} {hm}', tz=NY))
        a, b, c3, z = g('13:59'), g('14:02'), g('14:30'), g('15:59')
        if None in (a, b, c3, z): continue
        bp = lambda u, v: (v - u) / u * 1e4
        cost = cost_bp if cost_bp is not None else cost_pt / b * 1e4
        out.append(dict(d=d, K=bp(a, b), Y1=bp(b, c3), Y2=bp(c3, z), Y3=bp(b, z), cost=cost))
    return pd.DataFrame(out)
E = {'2012-19 CFD': rows(cfd, pd.Timestamp('2012-01-01'), pd.Timestamp('2019-12-31'), cost_bp=0.942),
     '2020-25 MNQ': rows(mnq, pd.Timestamp('2020-01-01'), pd.Timestamp('2025-12-31'), cost_pt=1.5)}
res = {}
for era, D in E.items():
    print(f'== {era}: FOMC days {len(D)} | mean |K| {D.K.abs().mean():.1f} bp')
    for y in ('Y1', 'Y2', 'Y3'):
        r = stats.spearmanr(D.K, D[y]); res[(era, y)] = r.correlation
        print(f'   K -> {y}: rho {r.correlation:+.3f} p {r.pvalue:.3f}')
for y in ('Y1', 'Y2', 'Y3'):
    a, b = res[('2012-19 CFD', y)], res[('2020-25 MNQ', y)]
    same = np.sign(a) == np.sign(b) and min(abs(a), abs(b)) >= .2
    sg = np.sign(a + b)
    nets = {era: (sg * np.sign(D.K) * D[y] - D.cost).mean() for era, D in E.items()}
    print(f'{y}: same sign & |rho|>=.2 in both eras: {same} | trade ({"follow" if sg > 0 else "fade"} K) net bp:', {k: round(v, 2) for k, v in nets.items()},
          '| SELECT' if same and all(v > 0 for v in nets.values()) else '')
