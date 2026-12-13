"""v23.128 per reports/PREREG_AUCTION_SHARE_SPX_V23_128.md."""
import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
NY = 'America/New_York'
X = []
for f in sorted(glob.glob('data/dukascopy_index/USA500IDXUSD/*.pkl')):
    if '2012-01-01' <= f[-14:-4] <= '2025-12-31': X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index()
X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY); X = X[~X.index.duplicated()]
R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]
rows = []
for era, lo, hi in (('A', 2012, 2019), ('B', 2020, 2025)):
    E, ms, keep = [], [], []
    for d, g in R[(R.index.year >= lo) & (R.index.year <= hi)].groupby(R.index[(R.index.year >= lo) & (R.index.year <= hi)].date):
        if len(g) < 380 or g.c.nunique() < 50: continue
        t0 = g.index[0]
        if t0.strftime('%H:%M') != '09:30' or len(g) < 390: continue
        o, c = g.o.values, g.c.values
        m = (c[4] / o[0] - 1) * 1e4; ms.append(m)
        keep.append((pd.Timestamp(d), m, (c[0] / o[0] - 1) * 1e4, (c[-1] / o[5] - 1) * 1e4))
    cut = pd.Series(np.abs(ms)).shift(1).rolling(250, min_periods=120).quantile(2 / 3).values
    for (d, m, m1, fwd), q in zip(keep, cut):
        if abs(m) > q and m != 0: E.append(dict(day=d, share=m1 / m, net=np.sign(m) * fwd - 1.0))
    E = pd.DataFrame(E); E['med'] = E.share.shift(1).rolling(120, min_periods=60).median(); rows.append(E.dropna(subset=['med']))
E = pd.concat(rows); E['grp'] = np.where(E.share >= E.med, 'AUCTION', 'BUILD')
E['sub'] = pd.cut(E.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
a, b = E[E.grp == 'AUCTION'], E[E.grp == 'BUILD']
P = {}
t1 = stats.ttest_1samp(a.net, 0); P['P1'] = t1.pvalue / 2 if t1.statistic > 0 else 1 - t1.pvalue / 2
t2 = stats.ttest_ind(a.net, b.net, equal_var=False); P['P2'] = t2.pvalue / 2 if t2.statistic > 0 else 1 - t2.pvalue / 2
s1 = a.groupby('sub', observed=True).net.mean().round(2); s2 = (s1 - b.groupby('sub', observed=True).net.mean()).round(2)
print(f"S&P state days {len(E)} | AUCTION n {len(a)} {a.net.mean():+.2f} bp | BUILD n {len(b)} {b.net.mean():+.2f} bp")
print(f"P1 AUCTION by sub {s1.to_dict()} | P2 diff by sub {s2.to_dict()}")
h = multipletests(list(P.values()), method='holm')[1]
print(f"P1 Holm {h[0]:.4f} PASS {bool((s1 > 0).all() and h[0] < .05)} | P2 Holm {h[1]:.4f} PASS {bool((s2 > 0).all() and h[1] < .05)}")
