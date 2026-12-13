"""Freeze the ML-004 ridge model exactly as tested (trained on era A 2012-19, purged-OOF threshold) for the forward shadow.

Artifact: reports/ml/models/ML-004-LIN/ (model.pkl, meta.json). Boundary: re-applying it to era B must reproduce
the ML-004 A->B cell (279 trades, +0.283R per trade)."""
import hashlib, json, os, pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd

from two_era_rule_library import load
from odm1t_levers import sim, net_bp
from odm1t_mid_tier import tiers
from engine.ml import data
from engine.ml.features import ALL, DayContext, features_at
from engine.ml.pipeline import fit, models, oof_and_threshold

OUT = 'reports/ml/models/ML-004-LIN'; os.makedirs(OUT, exist_ok=True)


def events(raw, S, era):
    ctx = DayContext(S); rows = []
    for t in tiers(raw, era):
        if t['day'] not in ctx.idx: continue
        rows.append(dict(day=t['day'], si=ctx.idx[t['day']], tier=t['tier'], R=net_bp(t, sim(t)) / (0.25 * t['adr']), e=5, x=389, w=1.0,
                         **dict(zip(ALL, features_at(S, ctx, t['day'], 4, t['dir'])))))
    return pd.DataFrame(rows).sort_values('si').reset_index(drop=True)


if __name__ == '__main__':
    A, B = load(); S = data.sessions()
    EA, EB = events(A, S['A'], 'A'), events(B, S['B'], 'B')
    mk = models()['LIN']
    _, th = oof_and_threshold('LIN', mk, EA, ALL)
    m = fit('LIN', mk, EA[ALL].values, EA.R.values, EA.w.values)
    sel = m.predict(EB[ALL].values) > th
    n, mu = int(sel.sum()), float(EB.R[sel].mean())
    assert n == 279 and abs(mu - 0.283) < 0.0006, (n, mu)
    pickle.dump(m, open(f'{OUT}/model.pkl', 'wb'))
    meta = dict(id='ML-004-LIN', frozen='2026-11-04', train='era A USATECH CFD 2012-2019 RTH, MID+TOP opening-move days',
                label='ODM1-T trade R (scripts/odm1t_levers.sim/net_bp)', features=ALL, threshold=float(th),
                feature_code_sha256=hashlib.sha256(open('engine/ml/features.py', 'rb').read()).hexdigest(),
                test_era_B=dict(trades=n, mean_R=round(mu, 4), top_rule_mean_R=0.1355),
                status='EXPLORATORY, forward shadow only (RESEARCH_RULES.md v24.3)')
    json.dump(meta, open(f'{OUT}/meta.json', 'w'), indent=1)
    sel_days = EB.loc[sel, ['day', 'tier', 'R']]; sel_days.to_csv(f'{OUT}/era_B_selected_days.csv', index=False)
    EB[['day', 'tier', 'R']].assign(take=sel, pred=m.predict(EB[ALL].values)).to_csv(f'{OUT}/era_B_all_days.csv', index=False)
    print(f'frozen: threshold {th:.5f}; era B reproduces {n} trades, mean {mu:+.4f}R; feature hash {meta["feature_code_sha256"][:12]}')
