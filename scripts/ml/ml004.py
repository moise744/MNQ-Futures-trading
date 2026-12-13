"""ML-004 per reports/ml/PREREG_ML004.md: meta-model on the real ODM1-T trade outcome (MID + TOP opening moves)."""
import json, sys, time
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd

from two_era_rule_library import load
from odm1t_levers import sim, net_bp
from odm1t_mid_tier import tiers
from engine.ml import data
from engine.ml.cv import cpcv
from engine.ml.features import ALL, DayContext, features_at
from engine.ml.pipeline import fit, models, oof_and_threshold

OPEN = ['open5', 'open5_rank']; t_start = time.time()
A, B = load(); S = data.sessions()
EV = {}
for era, raw in (('A', A), ('B', B)):
    ctx = DayContext(S[era]); rows = []
    for t in tiers(raw, era):
        if t['day'] not in ctx.idx: continue
        R = net_bp(t, sim(t)) / (0.25 * t['adr'])
        rows.append(dict(day=t['day'], si=ctx.idx[t['day']], tier=t['tier'], R=R, e=5, x=389, w=1.0,
                         **dict(zip(ALL, features_at(S[era], ctx, t['day'], 4, t['dir'])))))
    EV[era] = pd.DataFrame(rows).sort_values('si').reset_index(drop=True)
    top = EV[era][EV[era].tier == 'TOP'].R.mean()
    print(f"era {era}: {len(EV[era])} events ({(EV[era].tier=='TOP').sum()} TOP), TOP mean R {top:+.4f} (boundary v23.194: {'+0.1963' if era=='A' else '+0.1355'}), "
          f"MID mean R {EV[era][EV[era].tier=='MID'].R.mean():+.4f}", flush=True)

yrs = {era: (EV[era].day.max() - EV[era].day.min()).days / 365.25 for era in 'AB'}
mean = lambda x: float(np.mean(x)) if len(x) else float('nan')
rows = []
for tr, te in (('A', 'B'), ('B', 'A')):
    Tr, Te = EV[tr], EV[te]; top = Te.tier.values == 'TOP'
    for mname, mk in models().items():
        r = dict(train=tr, model=mname, top_R=mean(Te.R[top]), top_Ryr=Te.R[top].sum() / yrs[te], top_n=int(top.sum()),
                 all_R=mean(Te.R), all_Ryr=Te.R.sum() / yrs[te])
        for tag, cols in (('full', ALL), ('open', OPEN)):
            _, th = oof_and_threshold(mname, mk, Tr, cols)
            if th is None: r[f'{tag}_R'] = np.nan; r[f'{tag}_Ryr'] = 0.0; r[f'{tag}_n'] = 0; continue
            sel = fit(mname, mk, Tr[cols].values, Tr.R.values, Tr.w.values).predict(Te[cols].values) > th
            r[f'{tag}_R'] = mean(Te.R[sel]); r[f'{tag}_Ryr'] = Te.R[sel].sum() / yrs[te]; r[f'{tag}_n'] = int(sel.sum())
            if tag == 'full':
                r['full_top_share'] = float((sel & top).sum() / max(sel.sum(), 1))
                ys = Te.day.dt.year; h = np.where(ys <= (2022 if te == 'B' else 2015), 1, 2)
                r['full_h1'] = mean(Te.R[sel & (h == 1)]); r['full_h2'] = mean(Te.R[sel & (h == 2)])
        rows.append(r)
cp = []
for era in 'AB':
    E = EV[era]; t0 = E.si.values * 1000 + 5; t1 = E.si.values * 1000 + 389
    for mname, mk in models().items():
        for tri, tei, combo in cpcv(t0, t1, 6, 2, 1000):
            Trs = E.iloc[tri].reset_index(drop=True); Tes = E.iloc[tei]
            _, th = oof_and_threshold(mname, mk, Trs, ALL)
            if th is None: cp.append(dict(era=era, model=mname, vs_top=np.nan)); continue
            sel = fit(mname, mk, Trs[ALL].values, Trs.R.values, Trs.w.values).predict(Tes[ALL].values) > th
            cp.append(dict(era=era, model=mname, sel_R=mean(Tes.R[sel]), vs_top=mean(Tes.R[sel]) - mean(Tes.R[Tes.tier == 'TOP'])))
R = pd.DataFrame(rows); C = pd.DataFrame(cp)
pd.set_option('display.width', 250)
print('\n=== test era (R per trade; R per year) ===\n' + R.round(3).to_string(index=False))
cs = C.groupby(['era', 'model']).vs_top.agg(share=lambda s: (s > 0).mean(), mean='mean')
print('\n=== CPCV: FULL vs TOP rule within era ===\n' + cs.round(3).to_string())
verdict = {}
for m in ('LIN', 'GBM'):
    g = R[R.model == m]
    c = [bool((g.full_R > g.top_R).all()), bool((g.full_Ryr >= g.top_Ryr).all()), bool((g.full_R > g.open_R).all()),
         bool((cs.xs(m, level='model')['share'] >= 0.7).all())]
    verdict[m] = dict(c1=c[0], c2=c[1], c3=c[2], c4=c[3], PASS=all(c))
print('\nverdict:', json.dumps(verdict))
R.to_csv('reports/ml/out/ml004_compare.csv', index=False); C.to_csv('reports/ml/out/ml004_cpcv.csv', index=False)
print(f'runtime {time.time()-t_start:.0f}s')
