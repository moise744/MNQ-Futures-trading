"""OER1 one-shot sign check on sealed S2 (MNQ 2026 Jan-May), per the freeze block in reports/PREREG_OVERNIGHT_EOD_REVERSAL_V23_99.md."""
import pickle
import numpy as np, pandas as pd
from scipy import stats
C = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))
COST = 2.0


def nights(X, roll_guard=None):
    X = X[~X.index.duplicated()].sort_index()
    def at(day, hhmm, col):
        try: return X.at[pd.Timestamp(f'{day} {hhmm}', tz='America/New_York'), col]
        except KeyError: return np.nan
    rth = X.between_time('09:30', '15:59'); cnt = rth.groupby(rth.index.date).size()
    days = [d for d in sorted(set(rth.index.date)) if cnt[d] >= 380]; rows = []
    for d0, d1 in zip(days[:-1], days[1:]):
        if (pd.Timestamp(d1) - pd.Timestamp(d0)).days > 4: continue
        if roll_guard and roll_guard[0] <= str(d0) <= roll_guard[1]: continue
        v = [at(d0, '15:29', 'close'), at(d0, '15:59', 'close'), at(d0, '16:00', 'open'), at(d1, '09:30', 'open')]
        if np.isnan(v).any(): continue
        rows.append(dict(day=pd.Timestamp(d0), E=(v[1] / v[0] - 1) * 1e4, ep=v[2], xp=v[3], on=(v[3] / v[2] - 1) * 1e4))
    return pd.DataFrame(rows)


warm = nights(C['old'][C['old'].index >= '2024-11-01'])                 # 2025 warm-up for the causal cut-offs
warm = warm[warm.day.dt.year == 2025]
s2 = nights(C['new'], roll_guard=('2026-03-10', '2026-03-20'))
s2 = s2[(s2.day >= '2026-01-01') & (s2.day <= '2026-05-31')]
allE = pd.concat([warm.assign(s2=False), s2.assign(s2=True)], ignore_index=True)
q = allE.E.shift(1)
allE['hi'] = allE.E > q.rolling(250, min_periods=120).quantile(2 / 3); allE['lo'] = allE.E < q.rolling(250, min_periods=120).quantile(1 / 3)
S = allE[allE.s2].copy()
print(f'S2 nights {len(S)} ({S.day.min().date()}..{S.day.max().date()}); roll window 2026-03-10..20 excluded')
rho, p = stats.spearmanr(S.E, S.on)
tr = S[S.hi | S.lo].copy(); tr['dir'] = np.where(tr.hi, -1, 1); tr['pts'] = tr.dir * (tr.xp - tr.ep) - COST
print(f'rho(E, overnight) {rho:+.3f} (p {p:.3f})')
print(f'OER1 trades {len(tr)}: net {tr.pts.mean():+.2f} pt (${tr.pts.mean() * 2:+.2f}/night/micro), median {tr.pts.median():+.2f}, win {(tr.pts > 0).mean():.0%}, total ${tr.pts.sum() * 2:+.0f}')
print('by month $:', tr.groupby(tr.day.dt.to_period('M')).pts.sum().mul(2).round(0).to_dict())
print('S2 PASS (sign check):', bool(tr.pts.mean() > 0 and rho < 0))
