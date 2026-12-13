"""v24.8 descriptive: ML-005 ridge vs the ODM1-T rule, year by year (Databento only).

OUT-OF-SAMPLE per year: 2023-25 judged by the model trained on 2020-22, 2020-22 by the model trained on 2023-25 (ML-005 W1/W2,
same code and threshold rule). IN-SAMPLE: the frozen shadow model ML-005-LIN (trained on all 2020-25), reference only.
2026 Jan-May: the frozen model never saw it (descriptive; the ODM1 family touched 2026 earlier). $ = one MNQ micro."""
import json, pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
from two_era_rule_library import to_sessions
from odm1t_levers import sim, net_bp, E0
from odm1t_mid_tier import tiers
from engine.ml import data
from engine.ml.features import ALL, DayContext, features_at
from engine.ml.pipeline import fit, models, oof_and_threshold

S = dict(data.sessions()['B'])
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
S.update(to_sessions(pd.concat([g for k, g in D.items() if k.year == 2026]).sort_index(), ['open', 'high', 'low', 'close']))
ctx = DayContext(S); rows = []
for t in tiers(S, 'B'):
    nb = net_bp(t, sim(t)); ep = t['a'][0][E0]
    rows.append(dict(day=t['day'], si=ctx.idx[t['day']], tier=t['tier'], R=nb / (0.25 * t['adr']), usd=nb / 1e4 * ep * 2.0, e=5, x=389, w=1.0,
                     **dict(zip(ALL, features_at(S, ctx, t['day'], 4, t['dir'])))))
E = pd.DataFrame(rows).sort_values('si').reset_index(drop=True); E['year'] = E.day.dt.year
H = E[E.year <= 2025].reset_index(drop=True); F = E[E.year == 2026].reset_index(drop=True)
assert len(H) == 895 and abs(H[H.tier == 'TOP'].R.mean() - 0.1355) < 5e-4, (len(H), H[H.tier == 'TOP'].R.mean())
mk = models()['LIN']
oos = pd.Series(False, index=H.index)
for tr, te in ((H.year <= 2022, H.year >= 2023), (H.year >= 2023, H.year <= 2022)):
    Tr = H[tr].reset_index(drop=True); _, th = oof_and_threshold('LIN', mk, Tr, ALL)
    oos[te] = fit('LIN', mk, Tr[ALL].values, Tr.R.values, Tr.w.values).predict(H[te][ALL].values) > th
m = pickle.load(open('reports/ml/models/ML-005-LIN/model.pkl', 'rb')); th = json.load(open('reports/ml/models/ML-005-LIN/meta.json'))['threshold']
ins = m.predict(H[ALL].values) > th; f26 = m.predict(F[ALL].values) > th


def agg(g):
    return pd.Series(dict(trades=len(g), mean_R=g.R.mean() if len(g) else np.nan, total_R=g.R.sum(), usd=g.usd.sum(), win=(g.R > 0).mean() if len(g) else np.nan))


out = []
for y in sorted(H.year.unique()):
    g = H[H.year == y]
    out.append(dict(year=int(y), **{f'rule_{k}': v for k, v in agg(g[g.tier == 'TOP']).items()},
                    **{f'oos_{k}': v for k, v in agg(g[oos[g.index]]).items()}, **{f'ins_{k}': v for k, v in agg(g[ins[g.index]]).items()}))
out.append(dict(year='2026 Jan-May', **{f'rule_{k}': v for k, v in agg(F[F.tier == 'TOP']).items()}, **{f'oos_{k}': v for k, v in agg(F[f26]).items()},
                **{f'ins_{k}': np.nan for k in ('trades', 'mean_R', 'total_R', 'usd', 'win')}))
T = pd.DataFrame(out)
tot = dict(year='2020-25 total', **{f'rule_{k}': v for k, v in agg(H[H.tier == 'TOP']).items()}, **{f'oos_{k}': v for k, v in agg(H[oos]).items()},
           **{f'ins_{k}': v for k, v in agg(H[ins]).items()})
T = pd.concat([T, pd.DataFrame([tot])], ignore_index=True)
pd.set_option('display.width', 250)
print(T[['year', 'rule_trades', 'rule_mean_R', 'rule_total_R', 'rule_usd', 'oos_trades', 'oos_mean_R', 'oos_total_R', 'oos_usd', 'ins_trades', 'ins_mean_R', 'ins_total_R', 'ins_usd']].round(3).to_string(index=False))
T.to_csv('reports/ml/out/ml005_yearly.csv', index=False)
