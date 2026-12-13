"""v23.82 per reports/PREREG_FOMC_MINUTES_TWO_ERA_V23_82.md"""
import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
NY = 'America/New_York'
MIN = set(pd.to_datetime(pd.read_csv('data/fomc_minutes/minutes_release_dates.csv').minutes_release_date).dt.date)
def ev(R, c, cost):
    out = []
    for d, g in R.groupby(R.index.date):
        if len(g) < 380: continue
        a = g[c].get(pd.Timestamp(f'{d} 13:59', tz=NY)); b = g[c].get(pd.Timestamp(f'{d} 14:04', tz=NY)); z = g[c].get(pd.Timestamp(f'{d} 15:59', tz=NY))
        if a is None or b is None or z is None: continue
        out.append(dict(day=pd.Timestamp(d), K=(b / a - 1) * 1e4, rest=(z / b - 1) * 1e4, cost=cost if cost else 1.5 / b * 1e4, minutes=d in MIN, wed=pd.Timestamp(d).weekday() == 2))
    return pd.DataFrame(out)
X = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
X = X[~X.index.duplicated()]; R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
S = pd.concat([ev(R, 'c', 0.942), ev(pd.concat([g for k, g in D.items() if 2020 <= k.year <= 2025]).sort_index(), 'close', None)]).reset_index(drop=True)
S['sub'] = pd.cut(S.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
S['fade'] = -np.sign(S.K) * S.rest - S.cost
E = S[S.minutes]; P = S[S.wed & ~S.minutes]
print('minutes events matched', len(E), 'of', len(MIN), '| mean |K| minutes', round(E.K.abs().mean(), 1), 'bp vs other Wed', round(P.K.abs().mean(), 1))
t = stats.ttest_1samp(E.fade, 0); p1 = t.pvalue / 2 if t.statistic > 0 else 1.0
print(f"M1 fade net {E.fade.mean():+.2f} bp median {E.fade.median():+.2f} p1 {p1:.3f} | by sub {E.groupby('sub', observed=True).fade.agg(['mean', 'count']).round(2).to_dict('index')}")
rho, p = stats.spearmanr(E.K, E.rest); p2 = p / 2 if rho < 0 else 1.0
print(f"M2 rho {rho:+.3f} p1 {p2:.3f} | by sub {({k: round(stats.spearmanr(g.K, g.rest)[0], 3) for k, g in E.groupby('sub', observed=True)})}")
tp = stats.ttest_ind(E.fade, P.fade); print(f"placebo other Wednesdays fade {P.fade.mean():+.2f} (n {len(P)}) | minutes minus placebo p {tp.pvalue:.3f}")
print('Holm', multipletests([p1, p2], method='holm')[1].round(3))
