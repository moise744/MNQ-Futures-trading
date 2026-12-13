"""v24.13 hunt loop #1 per reports/PREREG_GEX_DIX_STATE_V24_13.md (Databento only)."""
import json, pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from scipy import stats
from odm1t_levers import sim, net_bp
from odm1t_mid_tier import tiers
from engine.ml import data

G = pd.read_csv('data/external_macro/squeezemetrics_dix_gex.csv', parse_dates=['date']).set_index('date').sort_index()
G['gex_rank'] = G.gex.rolling(250, min_periods=120).apply(lambda x: (x[:-1] < x[-1]).mean(), raw=True)
G['dz'] = (G.dix - G.dix.shift(1).rolling(60).mean()) / G.dix.shift(1).rolling(60).std()
G['dz_q'] = G.dz.shift(1).rolling(250, min_periods=120).quantile(2 / 3)
G['dix_high'] = G.dz > G.dz_q
prior = lambda d, col: G[col][G.index < pd.Timestamp(d)].iloc[-1]          # value known before session d (prior date)

S = data.sessions()['B']
T = pd.DataFrame([dict(day=pd.Timestamp(t['day']), R=net_bp(t, sim(t)) / (0.25 * t['adr'])) for t in tiers(S, 'B') if t['tier'] == 'TOP'])
assert len(T) == 444 and abs(T.R.mean() - 0.1355) < 5e-4
T['gr'] = [prior(d, 'gex_rank') for d in T.day]; T['h'] = np.where(T.day.dt.year <= 2022, 'H1', 'H2')
T['st'] = np.select([T.gr <= 1 / 3, T.gr >= 2 / 3], ['LOW', 'HIGH'], 'MID')
# boundary: hand check of the PIT lookup
d0 = T.day.iloc[0]; print('PIT check', d0.date(), 'uses GEX date', G.index[G.index < d0][-1].date())

D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
X = pd.DataFrame([dict(day=pd.Timestamp(k), net=(g.close.iloc[-1] - g.open.iloc[0] - 1.5) / g.open.iloc[0] * 1e4) for k, g in sorted(D.items()) if len(g) == 390])
X['hi'] = [bool(prior(d, 'dix_high')) for d in X.day]; X['y'] = X.day.dt.year
X['h'] = np.select([X.y <= 2022, X.y <= 2025], ['H1', 'H2'], 'S2')

out = {}
print('\nG1 ODM1-T R by GEX state:\n', T.groupby(['h', 'st']).R.agg(['mean', 'size']).round(3).unstack(0))
g1 = {h: T[(T.h == h) & (T.st == 'LOW')].R.mean() - T[(T.h == h) & (T.st == 'HIGH')].R.mean() for h in ('H1', 'H2')}
t, p = stats.ttest_ind(T[T.st == 'LOW'].R, T[T.st == 'HIGH'].R, equal_var=False); p1 = p / 2 if t > 0 else 1 - p / 2
print('by year LOW-HIGH:', {y: round(g[g.st == 'LOW'].R.mean() - g[g.st == 'HIGH'].R.mean(), 3) for y, g in T.groupby(T.day.dt.year)})
out['G1'] = dict(diff=g1, p=p1)
Y = X[X.h != 'S2']
print('\nG2 long RTH net bp, DIX-high vs other:\n', Y.groupby(['h', 'hi']).net.agg(['mean', 'size']).round(2).unstack(0))
g2 = {h: (Y[(Y.h == h) & Y.hi].net.mean(), Y[(Y.h == h) & Y.hi].net.mean() - Y[(Y.h == h) & ~Y.hi].net.mean()) for h in ('H1', 'H2')}
t, p = stats.ttest_ind(Y[Y.hi].net, Y[~Y.hi].net, equal_var=False); p2 = p / 2 if t > 0 else 1 - p / 2
print('by year excess:', {y: round(g[g.hi].net.mean() - g[~g.hi].net.mean(), 2) for y, g in Y.groupby('y')})
out['G2'] = dict(high_net_and_excess=g2, p=p2)
ps = np.array([p1, p2]); o = np.argsort(ps); holm = np.empty(2); holm[o] = np.maximum.accumulate(ps[o] * np.array([2, 1])); holm = np.minimum(holm, 1)
out['G1']['PASS'] = bool(all(v > 0 for v in g1.values()) and p1 < .05 and holm[0] < .05)
out['G2']['PASS'] = bool(all(a > 0 and b > 0 for a, b in g2.values()) and p2 < .05 and holm[1] < .05)
out['holm'] = holm.tolist()
if out['G2']['PASS']:
    s = X[(X.h == 'S2') & X.hi]; out['G2']['S2'] = dict(n=len(s), net=float(s.net.mean()), PASS=bool(s.net.mean() > 0))
print('\n', json.dumps(out, indent=1, default=float)); json.dump(out, open('reports/gex_dix_state_v24_13.json', 'w'), indent=1, default=float)
