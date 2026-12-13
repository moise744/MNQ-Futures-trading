"""v23.146 per reports/PREREG_ODM1T_BRK_2026_V23_146.md."""
import pickle, sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import to_sessions
from odm1t_levers import entries, sim, net_bp, E0
M = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))
X = pd.concat([M['old'][M['old'].index >= '2025-01-01'], M['new']]); X = X[~X.index.duplicated()].sort_index()
R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]; S = to_sessions(R, ['open', 'high', 'low', 'close'])
T, days = entries(S, 'B'); pos = {d: i for i, d in enumerate(days)}; rows = []
for t in T:
    d = t['day']
    if d < pd.Timestamp('2026-01-01') or pd.Timestamp('2026-03-10') <= d <= pd.Timestamp('2026-03-20'): continue
    p = days[pos[d] - 1]; ph, pl = S[p][1].max(), S[p][2].min(); ep = t['a'][0][E0]
    out = (ep > ph) if t['dir'] > 0 else (ep < pl)
    rows.append(dict(day=d, grp='OUTSIDE' if out else 'INSIDE', net=net_bp(t, sim(t))))
D = pd.DataFrame(rows)
g = D.groupby('grp').net.agg(['size', 'mean', lambda v: (v > 0).mean()]); g.columns = ['n', 'mean_bp', 'win']; print(g.round(2).to_string())
print('supportive (OUTSIDE > INSIDE):', bool(D[D.grp == 'OUTSIDE'].net.mean() > D[D.grp == 'INSIDE'].net.mean()))
