"""v23.80 diligence (declared AFTER C1 passed; descriptive): is C1 just VIX or prior-day reversal? Trade version by sub-period."""
import numpy as np, pandas as pd, statsmodels.api as sm
from scipy import stats
src = open('scripts/implied_correlation_two_era.py').read().split("P = {}")[0]
exec(src)
V = pd.read_csv('data/external_macro/fred_vixcls.csv'); V.columns = ['d', 'v']; V['d'] = pd.to_datetime(V.d); V = V.set_index('d').v.replace('.', np.nan).astype(float).dropna()
VZ = (V - V.shift(1).rolling(250, min_periods=200).mean()) / V.shift(1).rolling(250, min_periods=200).std()
vk = VZ.copy(); vk.index = vk.index + pd.Timedelta(hours=16, minutes=15)
S['vz'] = [vk[vk.index < d + pd.Timedelta(hours=9, minutes=30)].iloc[-1] for d in S.day]
S['prev'] = S.rth.shift(1); S = S.dropna(subset=['vz', 'prev'])
print('corr(z, vix z)', round(S.z.corr(S.vz), 3), '| corr(z, prev RTH)', round(S.z.corr(S.prev), 3))
for nm, cols in (('z only', ['z']), ('z + vix z', ['z', 'vz']), ('z + vix z + prev rth + overnight', ['z', 'vz', 'prev', 'on'])):
    m = sm.OLS(S.rth, sm.add_constant(S[cols])).fit(cov_type='HAC', cov_kwds={'maxlags': 5}); print(f'{nm}: z coef {m.params.z:+.2f} bp/SD p {m.pvalues.z:.4f}', '' if 'vz' not in cols else f'| vz coef {m.params.vz:+.2f} p {m.pvalues.vz:.3f}')
for k, g in S.groupby('sub', observed=True):
    m = sm.OLS(g.rth, sm.add_constant(g[['z', 'vz', 'prev']])).fit(cov_type='HAC', cov_kwds={'maxlags': 5}); print(f'  sub {k}: z coef (controls) {m.params.z:+.2f} p {m.pvalues.z:.3f}')
# trade: long RTH open->close when z in causal top tercile; compare all days / bottom tercile; net
S['long_hi'] = S.rth - S.cost
for lab, sel in (('top tercile long', S.hi), ('bottom tercile long', S.lo), ('all days long', S.z == S.z)):
    g = S[sel]; t = stats.ttest_1samp(g.long_hi, 0)
    print(f"{lab}: n {len(g)} net {g.long_hi.mean():+.2f} bp median {g.long_hi.median():+.2f} win {(g.long_hi > 0).mean():.2f} p {t.pvalue:.3f} | by sub {g.groupby('sub', observed=True).long_hi.mean().round(2).to_dict()}")
hi = S[S.hi]; print('top-tercile years', hi.groupby(hi.day.dt.year).long_hi.mean().round(1).to_dict())
print('top minus bottom by sub', (S[S.hi].groupby('sub', observed=True).long_hi.mean() - S[S.lo].groupby('sub', observed=True).long_hi.mean()).round(2).to_dict())
