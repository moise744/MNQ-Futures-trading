"""Owner rules check (descriptive; frozen ODM1-T + the v23.183 protected add): R per trade and $ at a fixed $15 first-unit risk, Databento
2020-2025 (+2026 Jan-May descriptive). Extra CFD cost c points per unit. Max-loss check: the worst trade in R (must stay about -1 R = -$15)."""
import pickle, sys, itertools
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from odm1t_levers import sim, net_bp, E0, END
from odm1t_mid_tier import tiers
from engine.ml import data
from two_era_rule_library import to_sessions
src = open('scripts/odm1t_protected_add.py').read().split('\nA, B = load()')[0]; ns = {}
exec(compile(src.replace('from two_era_rule_library import load\n', ''), 'tadd', 'exec'), ns); tadd = ns['tadd']
S = dict(data.sessions()['B'])
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
S.update(to_sessions(pd.concat([g for k, g in D.items() if k.year == 2026]).sort_index(), ['open', 'high', 'low', 'close']))
rows = []
for t in tiers(S, 'B'):
    if t['tier'] != 'TOP':
        continue
    x, u2, R, ep = tadd(t); d = t['dir']; e0 = t['a'][0][E0] * (1 if d > 0 else -1)
    base = net_bp(t, sim(t)) / (0.25 * t['adr'])
    rows.append(dict(day=pd.Timestamp(t['day']), x=x, u2=u2, R=R, e0=e0, base=base))
Z = pd.DataFrame(rows); Z['y'] = Z.day.dt.year
H = Z[Z.y <= 2025]
assert len(H) == 444 and abs(H.base.mean() - 0.1355) < 5e-4
print(f"boundary OK: 444 ODM1-T trades, base {H.base.mean():+.4f} R; add fired on {H.u2.notna().mean():.0%}")
for c in (0.0, 1.0, 2.0):
    cost = 1.5 + c
    r = (Z.x - Z.e0 - cost) / Z.R + np.where(Z.u2.notna(), (Z.x - Z.u2.fillna(0) - cost) / Z.R, 0.0)
    usd = r * 15
    yr = usd.groupby(Z.y).sum(); eq = usd.cumsum()
    streak = max(len(list(g)) for k, g in itertools.groupby(usd < 0) if k)
    print(f"extra +{c:.0f} pt/unit: mean {r[Z.y<=2025].mean():+.3f} R/trade (2020-25) | worst trade {r.min():+.2f} R (${usd.min():+.0f}) | total ${usd.sum():+,.0f}; by year {yr.round(0).to_dict()} | max DD ${(eq-eq.cummax()).min():+,.0f} | losing run {streak}")
