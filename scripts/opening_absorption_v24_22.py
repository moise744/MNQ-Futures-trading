"""v24.22 per reports/PREREG_OPENING_ABSORPTION_V24_22.md. 2026 is computed ONLY if the 2020 discovery passes."""
import json, os, pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from scipy import stats
from odm1t_levers import sim, net_bp, E0
from odm1t_mid_tier import tiers
from engine.ml import data
from two_era_rule_library import to_sessions

S = dict(data.sessions()['B'])
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
S.update(to_sessions(pd.concat([g for k, g in D.items() if k.year == 2026]).sort_index(), ['open', 'high', 'low', 'close']))
PAN = 'reports/_mbo_cache/sec_panel'


def oa_of(day, d):
    f = f'{PAN}/{pd.Timestamp(day).date()}.parquet'
    if not os.path.exists(f): return np.nan
    p = pd.read_parquet(f, columns=['bv', 'sv']).iloc[:300]          # 09:30:00-09:34:59
    tot = p.bv.sum() + p.sv.sum()
    if tot <= 0: return np.nan
    return (p.sv.sum() if d > 0 else p.bv.sum()) / tot


rows = []
for t in tiers(S, 'B'):
    day = pd.Timestamp(t['day'])
    if day.year not in (2020, 2026): continue
    o, h, l, c = t['a']; d = t['dir']
    y = d * (c[389] - o[E0]) / o[E0] * 1e4 - 1.5 / o[E0] * 1e4
    rows.append(dict(day=day, tier=t['tier'], d=d, msize=abs(c[4] / o[0] - 1) * 1e4 / t['adr'], Y=y,
                     R=net_bp(t, sim(t)) / (0.25 * t['adr']), OA=oa_of(day, d)))
X = pd.DataFrame(rows).dropna(subset=['OA']); X['y'] = X.day.dt.year
# boundary: hand check of OA on one day
b = X[X.y == 2020].iloc[0]; pp = pd.read_parquet(f"{PAN}/{b.day.date()}.parquet").iloc[:300]
hand = (pp.sv.sum() if b.d > 0 else pp.bv.sum()) / (pp.bv.sum() + pp.sv.sum())
assert abs(hand - b.OA) < 1e-12
print(f'boundary OK ({b.day.date()} OA {b.OA:.3f}); days with panel: 2020 {int((X.y == 2020).sum())}, 2026 {int((X.y == 2026).sum())} (2026 not analysed unless 2020 passes)')


def partial_spearman(g):
    r = g[['OA', 'Y', 'msize']].rank()
    res = lambda v: v - np.polyval(np.polyfit(r['msize'], v, 1), r['msize'])
    rho, p = stats.pearsonr(res(r.OA), res(r.Y))
    return rho, (p / 2 if rho > 0 else 1 - p / 2)


G = X[X.y == 2020].copy()
rho, p = partial_spearman(G)
G['t3'] = pd.qcut(G.OA, 3, labels=['low', 'mid', 'high'])
tm = G.groupby('t3', observed=True)[['Y', 'R']].mean().round(3); tn = G.groupby('t3', observed=True).size()
raw = stats.spearmanr(G.OA, G.Y)
print(f'\n2020 discovery: n {len(G)}; OA median {G.OA.median():.3f}; corr(OA, size) {stats.spearmanr(G.OA, G.msize).correlation:+.3f}')
print(f'raw Spearman(OA, Y) {raw.correlation:+.3f}; partial (size-controlled) {rho:+.3f}, one-sided p {p:.3f}')
print('by OA tercile (Y bp, ODM1-T R):\n', pd.concat([tm, tn.rename('n')], axis=1).to_string())
print('by tier:', G.groupby('tier').apply(lambda g: round(stats.spearmanr(g.OA, g.Y).correlation, 3)).to_dict())
passed = bool(rho > 0 and p < .05 and tm.loc['high', 'Y'] > tm.loc['low', 'Y'])
out = dict(n=len(G), raw_rho=float(raw.correlation), partial_rho=float(rho), p=float(p), terciles=tm.to_dict(), discovery_PASS=passed)
if passed:
    med = float(G.OA.median()); H = X[X.y == 2026]; f = H[H.OA > med]
    out['S2'] = dict(n_all=len(H), Y_all=float(H.Y.mean()), n_filt=len(f), Y_filt=float(f.Y.mean()), PASS=bool(f.Y.mean() > H.Y.mean() and f.Y.mean() > 0))
    print('S2 one-shot:', out['S2'])
print('\n', json.dumps(out, indent=1, default=float)); json.dump(out, open('reports/opening_absorption_v24_22.json', 'w'), indent=1, default=float)
