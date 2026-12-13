"""v23.157 per reports/PREREG_ODM1T_SEC_REALISM_2026_V23_157.md."""
import os, pickle, sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import to_sessions
from odm1t_levers import entries, sim, net_bp
from odm1t_study import sec_sim
M = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))
X = pd.concat([M['old'][M['old'].index >= '2025-01-01'], M['new']]); X = X[~X.index.duplicated()].sort_index()
R6 = X.between_time('09:30', '15:59'); R6 = R6[R6.index.dayofweek < 5]
S6 = to_sessions(R6, ['open', 'high', 'low', 'close'])
T6 = [t for t in entries(S6, 'B')[0] if t['day'] >= pd.Timestamp('2026-01-01') and not (pd.Timestamp('2026-03-10') <= t['day'] <= pd.Timestamp('2026-03-20'))]
rows = []
for t in T6:
    if not os.path.exists(f"reports/_mbo_cache/sec_panel/{t['day'].strftime('%Y-%m-%d')}.parquet"): continue
    Rb = 0.25 * t['adr']; r = dict(day=t['day'].date(), dir=t['dir'], bar=net_bp(t, sim(t)))
    for dl in (0, 5, 30): r[f'sec{dl}'] = sec_sim(t['day'], t['dir'], Rb, dl, True)
    r['sec_trigger'] = sec_sim(t['day'], t['dir'], Rb, 0, False); rows.append(r)
D = pd.DataFrame(rows); print(D.round(2).to_string(index=False))
ok = D.dropna()
gap = ok.sec0.mean() - ok.bar.mean()
print(f"\n{len(ok)} trades with a panel: 1-minute {ok.bar.mean():+.2f} bp | seconds fill at trigger {ok.sec_trigger.mean():+.2f} | next second {ok.sec0.mean():+.2f} | gap {gap:+.2f} bp"
      f" -> {'REALISTIC' if abs(gap) <= 2 else 'FLAG'} | delay 5 s {ok.sec5.mean():+.2f}, 30 s {ok.sec30.mean():+.2f} | per-trade |gap| median {np.median(np.abs(ok.sec0 - ok.bar)):.2f}")
