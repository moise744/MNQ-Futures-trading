"""NQ-vs-S&P morning relative strength -> MNQ afternoon (v22.528). Pre-registered before any result. No MBO.
rel = log(MNQ 11:59/09:30 open) - beta * log(USA500 11:59/09:30), beta = OLS slope of daily 09:30->11:59 log returns
over the prior 60 sessions (causal); z = rel / sd(rel over the prior 60 sessions).
 R1 PRIMARY: prior-day VIX <= 20 and |z| > 1 -> MNQ in sign(rel) (tech-leadership continuation), 11:59 -> 15:59
 R2: all days, same rule.
Net of 1.5 pt; mirror (reversion) implied by a significantly negative net. DEV 2020-22 / VAL 2023-25 / 2026.
Survival: net > 0, p(net) < .05 in both DEV and VAL. USA500 = Dukascopy CFD quotes (broker-specific)."""
import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
rows = []
for f in sorted(glob.glob('data/dukascopy_index/USA500IDXUSD/*.pkl')): rows += pickle.load(open(f, 'rb'))
S = pd.DataFrame(rows, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); S.index = pd.to_datetime(S.index, utc=True).tz_convert('America/New_York')
S = S[~S.index.duplicated()]
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
v = pd.read_csv('data/external_macro/fred_vixcls.csv', parse_dates=['observation_date']); v['x'] = pd.to_numeric(v.VIXCLS, errors='coerce'); v = v.dropna().set_index('observation_date').x
R = []; prev = None
for d in sorted(D):
    g = D[d]
    if len(g) < 390: continue
    t0, t1 = g.index[0], g.index[149]
    s0, s1 = S.o.get(t0), S.c.get(t1)
    ok = prev is None or abs(g.open.iloc[0] / prev - 1) <= .015; prev = g.close.iloc[-1]
    vx = v[v.index < pd.Timestamp(d)]
    if s0 is None or s1 is None or not ok or not len(vx): continue
    R.append(dict(day=pd.Timestamp(d), rn=np.log(g.close.iloc[149] / g.open.iloc[0]), rs=np.log(s1 / s0), aft=g.close.iloc[389] - g.close.iloc[149], vix=vx.iloc[-1]))
X = pd.DataFrame(R); z = []; rel = []
for i in range(len(X)):
    if i < 60: z.append(np.nan); rel.append(np.nan); continue
    h = X.iloc[i - 60:i]; b = np.polyfit(h.rs, h.rn, 1)[0]; hr = h.rn - b * h.rs
    r = X.rn.iloc[i] - b * X.rs.iloc[i]; rel.append(r); z.append(r / hr.std())
X['z'] = z; X['rel'] = rel; X = X.dropna(); X['blk'] = X.day.dt.year.map(lambda y: 'DEV' if y <= 2022 else ('VAL' if y <= 2025 else 'F26'))
X['net'] = np.sign(X.rel) * X.aft - 1.5
for lab, m in [('R1 calm days (VIX<=20), |z|>1', (X.vix <= 20) & (X.z.abs() > 1)), ('R2 all days, |z|>1', X.z.abs() > 1)]:
    print(lab)
    for b, g in X[m].groupby('blk'): print(f'   {b}: n={len(g):4d} net={g.net.mean():+7.2f} win={(g.net > 0).mean():.2f} p={stats.ttest_1samp(g.net, 0).pvalue:.3f}')
    for yr, g in X[m].groupby(X[m].day.dt.year): print(f'     {yr}: {g.net.mean():+6.1f} (n{len(g)})', end='')
    print()
X.to_csv('reports/nq_spx_morning_relative_days.csv', index=False)
