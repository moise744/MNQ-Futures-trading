"""Monday-RTH one-shot S3 test, per reports/PREREG_MONDAY_RTH_S3_V23_60.md."""
import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
NY = 'America/New_York'
X = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
X = X[~X.index.duplicated()]; R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]
rows = []
for d, g in R.groupby(R.index.date):
    if len(g) < 380: continue
    rows.append(dict(day=pd.Timestamp(d), wd=pd.Timestamp(d).weekday(), net=(g.c.iloc[-1] - g.o.iloc[0]) / g.o.iloc[0] * 1e4 - 0.942))
D = pd.DataFrame(rows); M = D[D.wd == 0]; O = D[D.wd != 0]
p = stats.ttest_1samp(M.net, 0, alternative='greater').pvalue
print(f'S3 sessions {len(D)} | Mondays {len(M)} | Monday NET bp mean {M.net.mean():+.2f} median {M.net.median():+.2f} win {(M.net > 0).mean():.2f} | one-sided p {p:.4f}')
print(f'Monday minus other days: {M.net.mean() - O.net.mean():+.2f} bp (Welch p {stats.ttest_ind(M.net, O.net, equal_var=False).pvalue:.3f})')
print('by weekday:', {k: round(g.net.mean(), 2) for k, g in D.groupby('wd')})
print('Mondays by year:', {y: round(g.net.mean(), 1) for y, g in M.groupby(M.day.dt.year)})
print('RESULT:', 'PASS' if M.net.mean() > 0 and p < .05 else 'FAIL')
