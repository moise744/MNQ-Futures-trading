"""v23.149 per reports/PREREG_ODM1T_10AM_RELEASES_V23_149.md."""
import sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
C = pd.read_csv('data/econ_calendar/Economic_calendar_US.csv')
C = C[(C.currency == 'USD') & (C.importance == 'high') & C.time.str.match(r'^\d\d:\d\d$', na=False)].copy()
ts = pd.to_datetime(C.date + ' ' + C.time, format='%d/%m/%Y %H:%M').dt.tz_localize('Europe/Berlin', ambiguous='NaT', nonexistent='NaT').dt.tz_convert('America/New_York')
C['ny'] = ts; C = C.dropna(subset=['ny'])
rel10 = set(C[(C.ny.dt.hour == 10) & (C.ny.dt.minute == 0)].ny.dt.normalize().dt.tz_localize(None))
print('10:00 NY high-importance release days:', len(rel10), '| examples', sorted(C[(C.ny.dt.hour == 10) & (C.ny.dt.minute == 0)].event.str[:28].value_counts().head(4).index.tolist()))
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    T, _ = entries(S, era)
    for t in T:
        if not (2015 <= t['day'].year <= 2024): continue
        rows.append(dict(day=t['day'], grp='REL10' if t['day'].normalize() in rel10 else 'OTHER', net=net_bp(t, sim(t))))
D = pd.DataFrame(rows); D['sub'] = pd.cut(D.day.dt.year, bins=[2014, 2019, 2022, 2024], labels=['15-19', '20-22', '23-24'])
g = D.groupby(['sub', 'grp'], observed=True).net.agg(['size', 'mean']); print(g.round(2).to_string())
diff = (D[D.grp == 'OTHER'].groupby('sub', observed=True).net.mean() - D[D.grp == 'REL10'].groupby('sub', observed=True).net.mean()).round(2)
t_ = stats.ttest_ind(D[D.grp == 'OTHER'].net, D[D.grp == 'REL10'].net, equal_var=False); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
print('pooled: REL10', round(D[D.grp == 'REL10'].net.mean(), 2), 'n', int((D.grp == 'REL10').sum()), '| OTHER', round(D[D.grp == 'OTHER'].net.mean(), 2))
print('OTHER - REL10 by sub-period:', diff.to_dict(), f'| one-sided p {p1:.4f} -> PASS {bool((diff > 0).all() and p1 < .05)}')
