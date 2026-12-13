"""EVT-1 per reports/options/PREREG_EVT1_ODM1_BINARY_TAILS.md (Databento MNQ only)."""
import json, pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from odm1t_mid_tier import tiers
from engine.ml import data
from two_era_rule_library import to_sessions

S = dict(data.sessions()['B'])
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
S.update(to_sessions(pd.concat([g for k, g in D.items() if k.year == 2026]).sort_index(), ['open', 'high', 'low', 'close']))
sig = {pd.Timestamp(t['day']): t['dir'] for t in tiers(S, 'B') if t['tier'] == 'TOP'}
days = sorted(S); o = {d: S[d] for d in days}
rng = pd.Series({d: S[d][1].max() - S[d][2].min() for d in days}); adr = rng.shift(1).rolling(20).median()
rows = []
for d in days:
    O, H, L, C = S[d]
    if np.isnan(adr[d]) or len(C) < 390: continue
    R = 0.25 * adr[d]; x = (C[389] - O[5]) / R
    rows.append(dict(day=pd.Timestamp(d), x=x, sig=sig.get(pd.Timestamp(d), 0)))
X = pd.DataFrame(rows); X['y'] = X.day.dt.year
assert (X.sig != 0).sum() >= 444 + 30, (X.sig != 0).sum()
K = [0, 1, 2, 3, 4, 5]


def probs(g):
    s = g[g.sig != 0]; ps = {k: float(((s.x * s.sig) > k).mean()) for k in K}
    pb = {k: float(0.5 * ((g.x > k).mean() + (-g.x > k).mean())) for k in K}
    return ps, pb, len(s)


out = {}
for nm, g in (('2020-22', X[X.y <= 2022]), ('2023-25', X[(X.y >= 2023) & (X.y <= 2025)]), ('2020-25', X[X.y <= 2025]), ('2026 Jan-May', X[X.y == 2026])):
    ps, pb, n = probs(g)
    out[nm] = {k: dict(P_signal=round(ps[k], 4), P_base=round(pb[k], 4), ratio=round(ps[k] / pb[k], 3) if pb[k] else None,
                       EV=round(100 * ps[k] - (100 * pb[k] + 2), 2)) for k in K}; out[nm]['n_signal'] = n
    print(f'\n{nm} (signal days {n}):'); print(pd.DataFrame({k: v for k, v in out[nm].items() if k != 'n_signal'}).T.to_string())
H = X[X.y <= 2025]; _, pb_all, _ = probs(H)
cheap = [k for k in K if pb_all[k] <= 0.09]; k1 = cheap[0]; test = [k1 - 1, k1]
s = H[H.sig != 0].reset_index(drop=True); b = np.random.default_rng(0)
pv = []
for k in test:
    hit = ((s.x * s.sig) > k).values.astype(float); diff = []
    for _ in range(10000):
        i = b.integers(0, len(hit), len(hit)); diff.append(hit[i].mean() - pb_all[k])
    pv.append(float((np.array(diff) <= 0).mean()))
o_ = np.argsort(pv); hm = np.empty(2); hm[o_] = np.minimum(np.maximum.accumulate(np.array(pv)[o_] * np.array([2, 1])), 1)
verdict = {}
for j, k in enumerate(test):
    a, c = out['2020-22'][k], out['2023-25'][k]
    verdict[f'k{k}'] = dict(base_all=pb_all[k], halves_edge=(round(a['P_signal'] - a['P_base'], 4), round(c['P_signal'] - c['P_base'], 4)),
                            EV_halves=(a['EV'], c['EV']), p=pv[j], holm=float(hm[j]),
                            PASS=bool(a['P_signal'] > a['P_base'] and c['P_signal'] > c['P_base'] and hm[j] < .05 and a['EV'] > 0 and c['EV'] > 0))
print('\ncheapest strikes tested:', test, json.dumps(verdict, indent=1))
json.dump(dict(table=out, verdict=verdict), open('reports/options/evt1_results.json', 'w'), indent=1, default=str)
