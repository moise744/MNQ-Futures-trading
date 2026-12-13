"""CPIR1 one-shot S3 test, exactly per reports/FREEZE_CPIR1_V23_58.md."""
import glob, json, pickle
import numpy as np, pandas as pd
from scipy import stats
NY = 'America/New_York'
J = json.load(open('data/prerelease/cleveland_nowcast/nowcast_month_2026-10-02.json')); rows = []
for ch in J:
    ty, tm = map(int, ch['chart']['subcaption'].split('-')); cats = [c for c in ch['categories'][0]['category'] if not c.get('vline')]
    def dt(lbl):
        m, d = map(int, lbl.split('/')); return pd.Timestamp(ty + (1 if m < tm else 0), m, d)
    ser = {s['seriesname']: [(dt(c['label']), float(e['value'])) for c, e in zip(cats, s['data']) if e.get('value') not in (None, '')] for s in ch['dataset']}
    a = ser.get('Actual Core CPI Inflation', [])
    if not a: continue
    pre = [v for d, v in ser.get('Core CPI Inflation', []) if d < a[0][0]]
    if pre: rows.append(dict(rel=a[0][0], s=a[0][1] - pre[-1]))
N = pd.DataFrame(rows); N = N[(N.rel.dt.year >= 2013) & (N.rel.dt.year <= 2019)]
X = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if '2013-01-01' <= f[-14:-4] < '2020-01-01': X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY); X = X[~X.index.duplicated()]
RTH = X.between_time('09:30', '15:59'); DAY = {pd.Timestamp(k): g for k, g in RTH.groupby(RTH.index.date)}
def rth_ret(d):
    w = DAY.get(pd.Timestamp(d.date()))
    if w is None or len(w) < 380: return None
    return (w.c.iloc[-1] - w.o.iloc[0]) / w.o.iloc[0] * 1e4
out, plc = [], []
for x in N.itertuples():
    if x.s == 0: continue
    r = rth_ret(x.rel)
    if r is not None: out.append(dict(rel=x.rel, net=np.sign(x.s) * r - 0.942))
    nd = x.rel + pd.offsets.BDay(1); r2 = rth_ret(nd)
    if r2 is not None: plc.append(np.sign(x.s) * r2 - 0.942)
T = pd.DataFrame(out); p = stats.ttest_1samp(T.net, 0, alternative='greater').pvalue
print(f'S3 CPI releases 2013-2019 tested: {len(T)} | NET bp mean {T.net.mean():+.2f} median {T.net.median():+.2f} win {(T.net > 0).mean():.2f} | one-sided p {p:.4f}')
print('by year:', {y: (round(g.net.mean(), 1), len(g)) for y, g in T.groupby(T.rel.dt.year)})
print(f'placebo (day after CPI): {np.mean(plc):+.2f} bp (n{len(plc)})')
print('RESULT:', 'PASS' if T.net.mean() > 0 and p < .05 else 'FAIL')
