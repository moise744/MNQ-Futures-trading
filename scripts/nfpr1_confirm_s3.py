"""NFPR1 confirmation #1 on sealed set S3 (exactly as specified in reports/FREEZE_NFPR1_V23_16.md, addendum written before
running). One shot. Dukascopy USATECHIDXUSD 1-min BID 2012-2019 (CFD; weaker evidence). BLS release dates 2012-2019."""
import glob, pickle, re
import numpy as np, pandas as pd
from scipy import stats
NY = 'America/New_York'
rows = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': rows += pickle.load(open(f, 'rb'))
X = pd.DataFrame(rows, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index()
X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY); X = X[~X.index.duplicated()]
links = open('data/prerelease/bls_empsit/archive_index.txt').read().split()
rel = sorted(pd.Timestamp(f'{m.group(3)}-{m.group(1)}-{m.group(2)}') for u in links for m in [re.search(r'empsit_(\d{2})(\d{2})(\d{4})', u)] if 2012 <= int(m.group(3)) <= 2019)
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
mnq_open = np.mean([g.open.iloc[0] for k, g in D.items() if pd.Timestamp('2020-01-01').date() <= k < pd.Timestamp('2026-01-01').date()])
COST_BP = 1.5 / mnq_open * 1e4
print(f'release dates 2012-2019: {len(rel)} | cost translation: 1.5 pt / mean MNQ open {mnq_open:.0f} = {COST_BP:.3f} bp')
def trade(day):
    w = X.loc[str(day.date())]; rth = w.between_time('09:30', '15:59')
    if len(rth) < 380: return None
    g = lambda hm, col: w[col].get(pd.Timestamp(f'{day.date()} {hm}', tz=NY))
    a, b, o, c = g('08:29', 'c'), g('09:29', 'c'), g('09:30', 'o'), g('15:59', 'c')
    if None in (a, b, o, c) or a == b: return None
    gross = -np.sign(b - a) * (c - o) / o * 1e4
    return gross
R = []; skipped = []
for day in rel:
    r = trade(day)
    (R.append(dict(day=day, gross=r)) if r is not None else skipped.append(day.date()))
T = pd.DataFrame(R); T['net'] = T.gross - COST_BP
p = stats.ttest_1samp(T.net, 0, alternative='greater').pvalue
print(f'valid events {len(T)} | skipped {len(skipped)}: {skipped}')
print(f'NET bp mean {T.net.mean():+.2f} median {T.net.median():+.2f} win {(T.net > 0).mean():.2f} | one-sided p {p:.4f} | gross mean {T.gross.mean():+.2f}')
print('by year (net bp):', {y: (round(g.net.mean(), 1), len(g)) for y, g in T.groupby(T.day.dt.year)})
print('RESULT:', 'PASS' if (T.net.mean() > 0 and p < .05) else 'FAIL')
# baseline: same construction on all other weekdays 2012-2019
days = sorted(set(X.index.normalize().tz_localize(None)))
relset = set(d.date() for d in rel); B = []
for day in days:
    if day.weekday() > 4 or day.date() in relset: continue
    r = trade(day)
    if r is not None: B.append(r - COST_BP)
print(f'baseline non-NFP days: n={len(B)} net bp mean {np.mean(B):+.2f} (p {stats.ttest_1samp(B, 0).pvalue:.3f}) | NFP minus baseline Welch p {stats.ttest_ind(T.net, B, equal_var=False).pvalue:.3f}')
T.to_csv('reports/nfpr1_s3_confirmation_trades.csv', index=False)
