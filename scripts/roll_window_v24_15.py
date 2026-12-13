"""v24.15 hunt loop #3 per reports/PREREG_ROLL_WINDOW_V24_15.md (Databento only, 2020-25)."""
import datetime as dt, json, pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from scipy import stats
from odm1t_levers import sim, net_bp
from odm1t_mid_tier import tiers
from engine.ml import data


def third_friday(y, m):
    d = dt.date(y, m, 15); return d + dt.timedelta(days=(4 - d.weekday()) % 7)


win = []
for y in range(2020, 2026):
    for m in (3, 6, 9, 12):
        tf = third_friday(y, m); win.append((tf - dt.timedelta(days=8), tf))
assert third_friday(2024, 3) == dt.date(2024, 3, 15) and win[0] == (dt.date(2020, 3, 12), dt.date(2020, 3, 20))
inroll = lambda d: any(a <= d <= b for a, b in win)

D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
X = pd.DataFrame([dict(day=k, o=g.open.iloc[0], c=g.close.iloc[-1], rng=g.high.max() - g.low.min()) for k, g in sorted(D.items()) if len(g) == 390 and k.year <= 2025])
X['net'] = (X.c - X.o - 1.5) / X.o * 1e4; X['adr'] = X.rng.shift(1).rolling(20).median(); X['rr'] = X.rng / X.adr
X['roll'] = X.day.map(inroll); X['h'] = np.where(pd.to_datetime(X.day).dt.year <= 2022, 'H1', 'H2')
print('roll sessions', int(X.roll.sum()), 'of', len(X))
S = data.sessions()['B']
T = pd.DataFrame([dict(day=pd.Timestamp(t['day']).date(), R=net_bp(t, sim(t)) / (0.25 * t['adr'])) for t in tiers(S, 'B') if t['tier'] == 'TOP'])
assert len(T) == 444; T['roll'] = T.day.map(inroll); T['h'] = np.where(pd.to_datetime(T.day).dt.year <= 2022, 'H1', 'H2')
out = {}
r1 = {h: (round(T[(T.h == h) & ~T.roll].R.mean() - T[(T.h == h) & T.roll].R.mean(), 3), int(((T.h == h) & T.roll).sum())) for h in ('H1', 'H2')}
t, p = stats.ttest_ind(T[~T.roll].R, T[T.roll].R, equal_var=False); p1 = p / 2 if t > 0 else 1 - p / 2
out['RW1'] = dict(other_minus_roll=r1, roll_R=round(T[T.roll].R.mean(), 3), other_R=round(T[~T.roll].R.mean(), 3), p=p1)
r2 = {h: round(X[(X.h == h) & X.roll].net.mean() - X[(X.h == h) & ~X.roll].net.mean(), 2) for h in ('H1', 'H2')}
t, p2 = stats.ttest_ind(X[X.roll].net, X[~X.roll].net, equal_var=False)
out['RW2'] = dict(roll_minus_other=r2, roll_net=round(X[X.roll].net.mean(), 2), other_net=round(X[~X.roll].net.mean(), 2), p=p2)
out['RW3'] = {h: (round(X[(X.h == h) & X.roll].rr.mean(), 3), round(X[(X.h == h) & ~X.roll].rr.mean(), 3)) for h in ('H1', 'H2')}
ps = np.array([p1, p2]); o = np.argsort(ps); hm = np.empty(2); hm[o] = np.maximum.accumulate(ps[o] * np.array([2, 1])); hm = np.minimum(hm, 1)
out['RW1']['PASS'] = bool(all(v[0] > 0 for v in r1.values()) and hm[0] < .05)
out['RW2']['PASS'] = bool(np.sign(r2['H1']) == np.sign(r2['H2']) and hm[1] < .05)
out['holm'] = hm.tolist()
print('by year ODM1-T R roll vs other:', {y: (round(g[g.roll].R.mean(), 2), int(g.roll.sum()), round(g[~g.roll].R.mean(), 2)) for y, g in T.groupby(pd.to_datetime(T.day).dt.year)})
print(json.dumps(out, indent=1, default=float)); json.dump(out, open('reports/roll_window_v24_15.json', 'w'), indent=1, default=float)
