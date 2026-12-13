"""HVMOM one-shot S3 test, exactly per reports/PREREG_HVMOM_S3_V23_37.md (written before running)."""
import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
NY = 'America/New_York'
v = pd.read_csv('data/external_macro/fred_vixcls.csv', parse_dates=['observation_date']); v['VIXCLS'] = pd.to_numeric(v.VIXCLS, errors='coerce')
v = v.dropna().set_index('observation_date').VIXCLS
rows = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': rows += pickle.load(open(f, 'rb'))
X = pd.DataFrame(rows, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index()
X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY); X = X[~X.index.duplicated()]
R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]
out = []
for day, g in R.groupby(R.index.date):
    if len(g) < 380: continue
    x = v[v.index < pd.Timestamp(day)]
    if not len(x): continue
    a, b = g.c.get(pd.Timestamp(f'{day} 11:59', tz=NY)), g.c.get(pd.Timestamp(f'{day} 15:59', tz=NY))
    o = g.o.iloc[0]
    if a is None or b is None or a == o: continue
    out.append(dict(day=pd.Timestamp(day), vix=x.iloc[-1], net=np.sign(a - o) * (b - a) / a * 1e4 - 0.942))
Y = pd.DataFrame(out); T = Y[Y.vix > 20]; P = Y[Y.vix <= 20]
p = stats.ttest_1samp(T.net, 0, alternative='greater').pvalue
print(f'S3 sessions {len(Y)} | VIX>20 days {len(T)}')
print(f'HVMOM NET bp mean {T.net.mean():+.2f} median {T.net.median():+.2f} win {(T.net > 0).mean():.2f} | one-sided p {p:.4f}')
print('by year:', {y: (round(g.net.mean(), 1), len(g)) for y, g in T.groupby(T.day.dt.year)})
print(f'placebo VIX<=20 days: {P.net.mean():+.2f} bp (n{len(P)})')
print('RESULT:', 'PASS' if (T.net.mean() > 0 and p < .05) else 'FAIL')
T.to_csv('reports/hvmom_s3_trades.csv', index=False)
