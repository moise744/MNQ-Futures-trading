"""Independent-era test of the FROZEN EARN and HVM rules on 2012-2019 (v22.524), data never used to find them.
Instrument: Dukascopy USATECHIDXUSD 1-minute BID (Nasdaq-100 CFD, broker quotes; a proxy for NQ, disclosed).
EARN: SEC 8-K Item 2.02 accepted 16:00-16:35 ET by AAPL/AMZN/GOOGL(incl. Google Inc.)/META/MSFT
      (data/sec_earnings_8k/megacap5_8k_item202_2011_2019.csv); R = close 16:10 - close 15:59; trade sign(R) 16:10 -> 16:54.
HVM:  prior-day FRED VIX > 20; trade sign(close 11:59 - open 09:30) from close 11:59 to close 15:59.
Cost 1.5 index points (NQ-equivalent). Pass (each, pre-registered): mean net > 0 and one-sided p < .05 over 2012-2019,
and positive in at least half of the years with >= 5 trades. Also reported: gross, per year, confound baselines
(ordinary-day continuation for EARN; always-long afternoon on VIX>20 days for HVM). Data coverage is checked first."""
import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
rows = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': rows += pickle.load(open(f, 'rb'))
X = pd.DataFrame(rows, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index()
X.index = pd.to_datetime(X.index, utc=True).tz_convert('America/New_York'); X = X[~X.index.duplicated()]
C, O = X.c, X.o
def px(s, day, hm): v = s.get(pd.Timestamp(f'{day} {hm}', tz='America/New_York')); return float(v) if v is not None else np.nan
days = sorted(set(X.index.date)); days = [d for d in days if pd.Timestamp(d).weekday() < 5]
cov = pd.Series({d: len(X.loc[str(d)].between_time('09:30', '15:59')) for d in days})
print('coverage: sessions', len(cov), 'with >=380 RTH minutes', (cov >= 380).sum(), '| by year:', cov[cov >= 380].groupby(pd.to_datetime(cov[cov >= 380].index).year).size().to_dict())
good = set(cov[cov >= 380].index)
def rep(x, lab):
    x = pd.Series(x).dropna(); p1 = stats.ttest_1samp(x, 0, alternative='greater').pvalue if len(x) > 2 else np.nan
    print(f'{lab:44s} n={len(x):4d} net={x.mean():+7.2f} med={x.median():+7.2f} win={(x > 0).mean():.2f} p(one-sided)={p1:.4f}'); return x, p1
# EARN
F = pd.read_csv('data/sec_earnings_8k/megacap5_8k_item202_2011_2019.csv'); F['t'] = pd.to_datetime(F.accepted_utc).dt.tz_convert('America/New_York')
F = F[(F.t.dt.hour == 16) & (F.t.dt.minute <= 35) & (F.t.dt.year >= 2012)]; ed = sorted(set(F.t.dt.date))
E, base = [], []
for d in days:
    a, b, e = px(C, d, '15:59'), px(C, d, '16:10'), px(C, d, '16:54')
    if not np.isfinite(a + b + e) or a == b: continue
    val = np.sign(b - a) * (e - b) - 1.5
    (E if d in ed else base).append(dict(day=pd.Timestamp(d), net=val))
E = pd.DataFrame(E); base = pd.DataFrame(base)
print('\n== EARN (earnings days found with data:', len(E), 'of', len(ed), ')')
xe, pe = rep(E.net, 'EARN frozen rule 2012-2019'); rep(base.net, 'baseline: same rule on ordinary days')
ye = E.groupby(E.day.dt.year).net.agg(['size', 'mean']); print(ye.round(1).T.to_string())
okE = xe.mean() > 0 and pe < .05 and (ye[ye['size'] >= 5]['mean'] > 0).mean() >= .5
# HVM
v = pd.read_csv('data/external_macro/fred_vixcls.csv', parse_dates=['observation_date']); v['x'] = pd.to_numeric(v.VIXCLS, errors='coerce'); v = v.dropna().set_index('observation_date').x
H, L = [], []
for d in days:
    if d not in good: continue
    vx = v[v.index < pd.Timestamp(d)]
    if not len(vx) or vx.iloc[-1] <= 20: continue
    o, m, c = px(O, d, '09:30'), px(C, d, '11:59'), px(C, d, '15:59')
    if not np.isfinite(o + m + c) or m == o: continue
    H.append(dict(day=pd.Timestamp(d), net=np.sign(m - o) * (c - m) - 1.5)); L.append(c - m)
H = pd.DataFrame(H)
print('\n== HVM (VIX>20 sessions with data:', len(H), ')')
xh, ph = rep(H.net, 'HVM frozen rule 2012-2019'); rep(pd.Series(L), 'baseline: always-long afternoon, VIX>20 days (gross)')
yh = H.groupby(H.day.dt.year).net.agg(['size', 'mean']); print(yh.round(1).T.to_string())
okH = xh.mean() > 0 and ph < .05 and (yh[yh['size'] >= 5]['mean'] > 0).mean() >= .5
print('\nEARN', 'PASS' if okE else 'FAIL', '| HVM', 'PASS' if okH else 'FAIL')
E.to_csv('reports/earn_independent_era_trades.csv', index=False); H.to_csv('reports/hvm_independent_era_trades.csv', index=False)
