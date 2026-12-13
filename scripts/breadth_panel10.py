"""v23.79: PREREG_BREADTH_PANEL_V23_12.md family B1/B2/B3 on the 10-stock mega-cap panel (addendum). Discovery MNQ 2020-2025."""
import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
NY = 'America/New_York'
NAMES = ['AAPL', 'AMD', 'AMZN', 'AVGO', 'COST', 'GOOGL', 'MSFT', 'NFLX', 'NVDA', 'TSLA']
mor = {}
for n in NAMES:
    rows = []
    for f in sorted(glob.glob(f'data/dukascopy_index/{n}USUSD/*.pkl')):
        if f[-14:-4] >= '2026-01-01': continue          # S2 sealed
        rows += pickle.load(open(f, 'rb'))
    X = pd.DataFrame(rows, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts'); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
    X = X[~X.index.duplicated()].sort_index()
    o = X.o[X.index.time == pd.Timestamp('09:30').time()]; c = X.c[X.index.time == pd.Timestamp('11:59').time()]
    o.index = o.index.date; c.index = c.index.date
    r = (c / o - 1).dropna(); r = r[r != 0]                     # flat = no valid quotes
    mor[n] = r
M = pd.DataFrame(mor); print('panel days', len(M), 'mean valid', M.notna().sum(1).mean().round(2))
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
rows = []
for k in sorted(k for k in D if 2020 <= k.year <= 2025):
    g = D[k]; a = g.close.get(pd.Timestamp(f'{k} 11:59', tz=NY)); z = g.close.get(pd.Timestamp(f'{k} 15:59', tz=NY))
    if a is None or z is None or k not in M.index: continue
    s = M.loc[k].dropna()
    if len(s) < 8: continue
    m = a - g.open.iloc[0]; sg = np.sign(m)
    if sg == 0: continue
    rows.append(dict(day=pd.Timestamp(k), m=m, aft=z - a, B=(np.sign(s) == sg).mean(), med=np.sign(s.median()), n=len(s)))
S = pd.DataFrame(rows); S['cont'] = np.sign(S.m) * S.aft - 1.5; S['rev'] = -np.sign(S.m) * S.aft - 1.5
S['half'] = np.where(S.day.dt.year <= 2022, 'H1', 'H2')
# boundary: B in [0,1], spot check one day
print('days', len(S), 'B dist', S.B.describe()[['mean', 'min', 'max']].round(2).to_dict())
P = {}
rho, p = stats.spearmanr(S.B, S.cont); X_ = sm.add_constant(S.B.values); h = sm.OLS(S.cont.values, X_).fit(cov_type='HAC', cov_kwds={'maxlags': 5})
terc = S.groupby(pd.qcut(S.B.rank(method='first'), 3, labels=['low', 'mid', 'high'])).cont.mean().round(2).to_dict()
P['B1'] = p / 2 if rho > 0 else 1.0
print(f"B1 rho {rho:+.3f} p {p:.3f} HAC slope {h.params[1]:+.1f} p {h.pvalues[1]:.3f} | terciles {terc} | halves {S.groupby('half').apply(lambda g: round(stats.spearmanr(g.B, g.cont)[0], 3)).to_dict()}")
for nm, sub, col in (('B2', S[S.med != np.sign(S.m)], 'rev'), ('B3', S[S.B >= 0.9], 'cont')):
    t = stats.ttest_1samp(sub[col], 0); P[nm] = t.pvalue / 2 if t.statistic > 0 else 1.0
    print(f"{nm}: n {len(sub)} net {sub[col].mean():+.2f} pt median {sub[col].median():+.1f} p {t.pvalue:.3f} | halves {sub.groupby('half')[col].mean().round(2).to_dict()} | years {sub.groupby(sub.day.dt.year)[col].mean().round(1).to_dict()}")
print('baseline all days: cont', round(S.cont.mean(), 2), 'rev', round(S.rev.mean(), 2))
print('Holm', dict(zip(P, multipletests(list(P.values()), method='holm')[1].round(3))))
