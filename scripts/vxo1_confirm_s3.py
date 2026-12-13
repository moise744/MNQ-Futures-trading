"""VXO1 one-shot confirmation on sealed S3, exactly per reports/FREEZE_VXO1_V23_33.md (written before running)."""
import glob, pickle, sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from soq_settlement_open import vix_expiries
NY = 'America/New_York'
rows = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': rows += pickle.load(open(f, 'rb'))
X = pd.DataFrame(rows, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index()
X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY); X = X[~X.index.duplicated()]
R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]
sess = {}
for day, g in R.groupby(R.index.date):
    if len(g) >= 380: sess[pd.Timestamp(day)] = g
vx = set(v for v in vix_expiries(2012, 2019, set(sess)) if v in sess)
COST = 0.942
out = []
for d, g in sess.items():
    c = g.c; o = g.o.iloc[0]
    c934, c1030 = c.get(pd.Timestamp(f'{d.date()} 09:34', tz=NY)), c.get(pd.Timestamp(f'{d.date()} 10:30', tz=NY))
    if c934 is None or c1030 is None or c934 == o: continue
    out.append(dict(day=d, vx=d in vx, wed=d.weekday() == 2, net=np.sign(c934 - o) * (c1030 - c934) / c934 * 1e4 - COST))
Y = pd.DataFrame(out); T = Y[Y.vx]; P = Y[Y.wed & ~Y.vx]
p = stats.ttest_1samp(T.net, 0, alternative='greater').pvalue
print(f'S3 sessions {len(Y)} | VIX expiries tested {len(T)} (rule gave {len(vx)} in-session)')
print(f'VXO1 NET bp mean {T.net.mean():+.2f} median {T.net.median():+.2f} win {(T.net > 0).mean():.2f} | one-sided p {p:.4f}')
print('by year:', {y: (round(g.net.mean(), 1), len(g)) for y, g in T.groupby(T.day.dt.year)})
print(f'placebo other Wednesdays {P.net.mean():+.2f} bp (n{len(P)}) | all other days {Y[~Y.vx].net.mean():+.2f}')
print('RESULT:', 'PASS' if (T.net.mean() > 0 and p < .05) else 'FAIL')
T.to_csv('reports/vxo1_s3_confirmation_trades.csv', index=False)
