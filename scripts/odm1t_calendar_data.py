"""Builds reports/odm1t_calendar.json: every ODM1-T trade (frozen v23.132 V2) and every no-signal session, MNQ 2020-2025 + 2026 Jan-May.
Reuses the tracker's trade_rows (same functions as the backtest). 1 micro = $2/pt; net after 1.5 pt per round turn."""
import json, pickle, sys
import pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load, to_sessions
from odm1t_daily import trade_rows
A, B = load()
D1 = trade_rows(B); days1 = [d for d in sorted(B)]
M = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))
X = pd.concat([M['old'][M['old'].index >= '2025-01-01'], M['new']]); X = X[~X.index.duplicated()].sort_index()
R6 = X.between_time('09:30', '15:59'); R6 = R6[R6.index.dayofweek < 5]
S6 = to_sessions(R6, ['open', 'high', 'low', 'close'])
D2 = trade_rows(S6); D2 = D2[(D2.date >= '2026-01-01') & ~D2.date.between('2026-03-10', '2026-03-20')]
days2 = [d for d in sorted(S6) if d >= pd.Timestamp('2026-01-01') and not (pd.Timestamp('2026-03-10') <= d <= pd.Timestamp('2026-03-20'))]
D = pd.concat([D1[D1.date < '2026-01-01'], D2]); D['usd'] = (D.net_pts * 2).round(2)
tr = {r.date: dict(d=r.direction[0], e=r.entry, r=r.R_pts, p=r.net_pts, u=r.usd, R=r.net_R, x=r.exit_time, why='T' if r.exit_reason.startswith('stop') else 'C') for r in D.itertuples()}
alld = sorted({str(d.date()) for d in days1 + days2})
out = [dict(date=d, **tr[d]) if d in tr else dict(date=d) for d in alld]
json.dump(out, open('reports/odm1t_calendar.json', 'w'), separators=(',', ':'))
print(len(alld), 'sessions,', len(tr), 'trades; total $', round(D.usd.sum()), '| by year:', D.groupby(D.date.str[:4]).usd.sum().round().to_dict())
