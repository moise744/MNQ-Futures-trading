import numpy as np, pandas as pd
from scipy import stats
from pandas.tseries.holiday import USFederalHolidayCalendar
exec(open('scripts/implied_correlation_two_era.py').read().split("P = {}")[0])
S['net'] = S.rth - S.cost
hol = set(USFederalHolidayCalendar().holidays('2012-01-01', '2025-12-31').date)
print('sessions on federal holidays:', S.day.dt.date.isin(hol).sum())
S2_ = S[~S.day.dt.date.isin(hol)]
for q in (0.5, 2 / 3, 0.75, 0.9):
    hi = S2_[S2_.z > S2_.z.shift(1).rolling(250, min_periods=120).quantile(q)]
    print(f'z above causal q{q:.2f}: n {len(hi)} net {hi.net.mean():+.2f} median {hi.net.median():+.2f} p {stats.ttest_1samp(hi.net, 0).pvalue:.3f} | by sub {hi.groupby("sub", observed=True).net.mean().round(1).to_dict()}')
