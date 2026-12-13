"""NDC2 one-shot confirmation on sealed S3, exactly per reports/NDC2_S3_CONFIRMATION_PREREG.md (written before running)."""
import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
NY = 'America/New_York'
rows = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': rows += pickle.load(open(f, 'rb'))
X = pd.DataFrame(rows, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index()
X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY); X = X[~X.index.duplicated()]
R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]
S = []
for day, g in R.groupby(R.index.date):
    if len(g) < 380: continue
    t10 = g.c.get(pd.Timestamp(f'{day} 10:00', tz=NY)); t15 = g.c.get(pd.Timestamp(f'{day} 15:59', tz=NY))
    S.append(dict(day=pd.Timestamp(day), hi=g.h.max(), lo=g.l.min(), close=g.c.iloc[-1], c10=t10, c1559=t15))
S = pd.DataFrame(S).reset_index(drop=True); S['rng'] = S.hi - S.lo
S['mean20'] = S.rng.rolling(20).mean().shift(1)          # 20 prior valid sessions (causal)
S['down'] = S.close < S.close.shift(1)
S['big'] = S.rng >= 1.2 * S.mean20
S['signal_next'] = (S.down & S.big).shift(1).fillna(False).astype(bool)   # yesterday's state -> trade today
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
mnq_open = np.mean([g.open.iloc[0] for k, g in D.items() if pd.Timestamp('2020-01-01').date() <= k < pd.Timestamp('2026-01-01').date()])
COST = 1.5 / mnq_open * 1e4
V = S.dropna(subset=['c10', 'c1559', 'mean20']).copy(); V = V[V.c10.notna() & V.c1559.notna()]
V['net'] = (V.c1559 - V.c10) / V.c10 * 1e4 - COST
T = V[V.signal_next]; B = V[~V.signal_next]
p = stats.ttest_1samp(T.net, 0, alternative='greater').pvalue
print(f'sessions {len(V)} | NDC2 signals {len(T)} ({len(T) / 8:.0f}/yr) | cost {COST:.3f} bp')
print(f'NDC2 NET bp mean {T.net.mean():+.2f} median {T.net.median():+.2f} win {(T.net > 0).mean():.2f} | one-sided p {p:.4f}')
print('by year:', {y: (round(g.net.mean(), 1), len(g)) for y, g in T.groupby(T.day.dt.year)})
print(f'baseline other days mean {B.net.mean():+.2f} bp | Welch NDC2-minus-baseline p {stats.ttest_ind(T.net, B.net, equal_var=False).pvalue:.3f}')
print('RESULT:', 'PASS' if (T.net.mean() > 0 and p < .05) else 'FAIL')
T.to_csv('reports/ndc2_s3_confirmation_trades.csv', index=False)
