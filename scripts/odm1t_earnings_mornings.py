"""v23.142 per reports/PREREG_ODM1T_EARNINGS_MORNINGS_V23_142.md."""
import sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp
NY = 'America/New_York'; NAMES = ['AAPL', 'MSFT', 'AMZN', 'GOOGL', 'META']
F = pd.concat([pd.read_csv(f'data/sec_earnings_8k/{f}.csv') for f in ('megacap5_8k_item202_2011_2019', 'megacap_8k_item202_2020_2026')])
F = F[F.ticker.isin(NAMES)]; acc = pd.to_datetime(F.acc_et, utc=True).dt.tz_convert(NY)
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    days = pd.DatetimeIndex(sorted(S)); opens = days + pd.Timedelta(hours=9, minutes=30)
    opens = opens.tz_localize(NY); post = set()
    for a in acc:
        k = opens.searchsorted(a)
        if k < len(days): post.add(days[k])
    T, _ = entries(S, era)
    for t in T: rows.append(dict(day=t['day'], era=era, grp='POST-EARN' if t['day'] in post else 'OTHER', net=net_bp(t, sim(t))))
D = pd.DataFrame(rows); D['sub'] = pd.cut(D.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
g = D.groupby(['era', 'grp']).net.agg(['size', 'mean', lambda v: (v > 0).mean()]); g.columns = ['n', 'mean_bp', 'win']; print(g.round(3).to_string())
diff = (D[D.grp == 'OTHER'].groupby('sub', observed=True).net.mean() - D[D.grp == 'POST-EARN'].groupby('sub', observed=True).net.mean()).round(2)
nsub = D[D.grp == 'POST-EARN'].groupby('sub', observed=True).size().to_dict()
t_ = stats.ttest_ind(D[D.grp == 'OTHER'].net, D[D.grp == 'POST-EARN'].net, equal_var=False); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
print('OTHER - POST-EARN by sub-period:', diff.to_dict(), '| post-earn n by sub', nsub, f'| one-sided p {p1:.4f} -> PASS {bool((diff > 0).sum() >= 3 and p1 < .05)}')
