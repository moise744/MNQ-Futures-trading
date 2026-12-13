"""v24.16 hunt loop #4 per reports/PREREG_ODM1T_ASYMMETRY_V24_16.md: time stop / widen-after-2R on ODM1-T (Databento only)."""
import json, pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from odm1t_levers import sim, net_bp, E0, END
from odm1t_mid_tier import tiers
from engine.ml import data
from two_era_rule_library import to_sessions


def sim2(t, ts=None, widen=False):
    """ODM1-T with an optional time stop at bar E0+ts-1 and an optional 1.5R trail once best >= entry + 2R."""
    o, h, l, c = t['a']; d = t['dir']
    O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
    R = 0.25 * t['adr'] / 1e4 * o[E0]; e0 = O[E0]; stop = e0 - R; best = e0
    for i in range(E0, END + 1):
        if L[i] <= stop: return [(e0, min(O[i], stop))]
        best = max(best, C[i]); k = 1.5 if (widen and best >= e0 + 2 * R) else 1.0
        stop = max(stop, best - k * R)
        if ts is not None and i == E0 + ts - 1 and C[i] <= e0 and i < END: return [(e0, O[i + 1])]
    return [(e0, C[END])]


S = dict(data.sessions()['B'])
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
S.update(to_sessions(pd.concat([g for k, g in D.items() if k.year == 2026]).sort_index(), ['open', 'high', 'low', 'close']))
V = {'BASE': {}, 'TS30': dict(ts=30), 'TS60': dict(ts=60), 'WIDEN': dict(widen=True), 'TS30+WIDEN': dict(ts=30, widen=True)}
rows = []
for t in tiers(S, 'B'):
    if t['tier'] != 'TOP': continue
    Rbp = 0.25 * t['adr']; r = dict(day=pd.Timestamp(t['day']), ref=net_bp(t, sim(t)) / Rbp)
    for v, kw in V.items(): r[v] = net_bp(t, sim2(t, **kw)) / Rbp
    rows.append(r)
T = pd.DataFrame(rows); T['y'] = T.day.dt.year
H = T[T.y <= 2025]; F = T[T.y == 2026]
assert len(H) == 444 and abs(H.BASE.mean() - 0.1355) < 5e-4 and np.allclose(T.BASE, T.ref), (len(H), H.BASE.mean())
print(f'boundary OK: BASE == frozen engine on all {len(T)} trades; 2020-25 mean {H.BASE.mean():+.4f}R')


def stats(x):
    x = np.asarray(x); eq = np.cumsum(x); dd = (eq - np.maximum.accumulate(np.r_[0, eq])[1:]).min()
    run = mx = 0
    for v in x:
        run = run + 1 if v <= 0 else 0; mx = max(mx, run)
    w, l = x[x > 0], x[x <= 0]
    return dict(n=len(x), mean=x.mean(), total=x.sum(), sharpe=x.mean() / x.std(), win=(x > 0).mean(), avg_win=w.mean(), avg_loss=l.mean(),
                worst=x.min(), best=x.max(), maxDD=dd, losing_streak=mx)


tab = []
for v in V:
    for nm, g in (('2020-22', H[H.y <= 2022]), ('2023-25', H[H.y >= 2023]), ('2020-25', H), ('2026 Jan-May', F)):
        tab.append(dict(variant=v, period=nm, **stats(g[v])))
Tb = pd.DataFrame(tab); pd.set_option('display.width', 250)
print('\n' + Tb.round(3).to_string(index=False))
rng = np.random.default_rng(0); res = {}
for v in list(V)[1:]:
    d = (H[v] - H.BASE).values; bs = rng.choice(d, (10000, len(d))).mean(1); p = float((bs <= 0).mean())
    a = Tb[(Tb.variant == v)].set_index('period'); b = Tb[Tb.variant == 'BASE'].set_index('period')
    b1 = all(a.loc[h, 'total'] >= b.loc[h, 'total'] and a.loc[h, 'sharpe'] >= b.loc[h, 'sharpe'] for h in ('2020-22', '2023-25'))
    b3 = (a.loc['2020-25', 'avg_loss'] > b.loc['2020-25', 'avg_loss']) if v.startswith('TS') else True
    if 'WIDEN' in v: b3 = b3 and a.loc['2020-25', 'avg_win'] > b.loc['2020-25', 'avg_win']
    res[v] = dict(diff=float(d.mean()), p=p, b1=bool(b1), b3=bool(b3))
ps = np.array([res[v]['p'] for v in res]); o = np.argsort(ps); m = len(ps)
hm = np.empty(m); hm[o] = np.minimum(np.maximum.accumulate(ps[o] * (m - np.arange(m))), 1)
for v, h_ in zip(res, hm): res[v]['holm'] = float(h_); res[v]['PASS'] = res[v]['b1'] and h_ < .05 and res[v]['b3']
print('\n' + json.dumps(res, indent=1))
print('\nby year total R:\n' + H.groupby('y')[list(V)].sum().round(2).to_string())
Tb.to_csv('reports/odm1t_asymmetry_v24_16.csv', index=False); json.dump(res, open('reports/odm1t_asymmetry_v24_16.json', 'w'), indent=1)
