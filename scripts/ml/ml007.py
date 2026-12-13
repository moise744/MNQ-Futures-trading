"""ML-007 per reports/ml/PREREG_ML007.md: Optuna tuning inside the training half, ML-006 skip-30 decision rule."""
import json, os, sys, time
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd, optuna, lightgbm as lgb
from scipy.stats import spearmanr
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from odm1t_levers import sim, net_bp, E0
from odm1t_mid_tier import tiers
from engine.ml import data
from engine.ml.cv import cpcv
from engine.ml.features import ALL, DayContext, features_at
from engine.ml.pipeline import fit, oof_and_threshold

optuna.logging.set_verbosity(optuna.logging.WARNING); t_start = time.time(); NT = 40
S = data.sessions()['B']; ctx = DayContext(S); rows = []
for t in tiers(S, 'B'):
    nb = net_bp(t, sim(t)); ep = t['a'][0][E0]
    rows.append(dict(day=t['day'], si=ctx.idx[t['day']], tier=t['tier'], R=nb / (0.25 * t['adr']), usd=nb / 1e4 * ep * 2.0, e=5, x=389, w=1.0,
                     **dict(zip(ALL, features_at(S, ctx, t['day'], 4, t['dir'])))))
E = pd.DataFrame(rows).sort_values('si').reset_index(drop=True)
assert len(E) == 895 and abs(E[E.tier == 'TOP'].R.mean() - 0.1355) < 5e-4


def maker(cls, p):
    if cls == 'LIN':
        return lambda: make_pipeline(SimpleImputer(strategy='median'), StandardScaler(), Ridge(alpha=p['alpha']))
    return lambda: lgb.LGBMRegressor(objective='huber', subsample=0.8, subsample_freq=1, verbose=-1, n_jobs=8, **p)


def space(cls, tr):
    if cls == 'LIN': return dict(alpha=tr.suggest_float('alpha', 1e-2, 1e3, log=True))
    return dict(num_leaves=tr.suggest_int('num_leaves', 4, 31), min_child_samples=tr.suggest_int('min_child_samples', 20, 200),
                learning_rate=tr.suggest_float('learning_rate', 0.01, 0.1, log=True), n_estimators=tr.suggest_int('n_estimators', 50, 400),
                colsample_bytree=tr.suggest_float('colsample_bytree', 0.5, 1.0), reg_lambda=tr.suggest_float('reg_lambda', 0.0, 10.0))


def tune(Tr):
    """returns (selected class, params, best objectives per class); objective = OOF Spearman on training TOP events."""
    top = Tr.tier.values == 'TOP'; best = {}
    for cls in ('LIN', 'GBM'):
        def obj(tr):
            p = space(cls, tr); oof, _ = oof_and_threshold(cls, maker(cls, p), Tr, ALL)
            return float(spearmanr(oof[top], Tr.R.values[top]).correlation)
        st = optuna.create_study(direction='maximize', sampler=optuna.samplers.TPESampler(seed=0)); st.optimize(obj, n_trials=NT)
        best[cls] = (st.best_value, st.best_params)
    sel = max(best, key=lambda c: best[c][0])
    return sel, best[sel][1], {c: round(v[0], 4) for c, v in best.items()}


def apply(cls, p, Tr, Te, q):
    mk = maker(cls, p); oof, _ = oof_and_threshold(cls, mk, Tr, ALL)
    pt = fit(cls, mk, Tr[ALL].values, Tr.R.values, Tr.w.values).predict(Te[ALL].values)
    th = np.quantile(oof[Tr.tier.values == 'TOP'], q); return (Te.tier.values == 'TOP') & (pt > th)


yrs = lambda D: (D.day.max() - D.day.min()).days / 365.25
H1, H2 = E[E.day.dt.year <= 2022].reset_index(drop=True), E[E.day.dt.year >= 2023].reset_index(drop=True)
res, picks = [], []
for wname, Tr, Te in (('W1 20-22>23-25', H1, H2), ('W2 23-25>20-22', H2, H1)):
    cls, p, objs = tune(Tr); topTe = Te.tier.values == 'TOP'; Y = yrs(Te)
    r = dict(walk=wname, cls=cls, inner_obj=json.dumps(objs), params=json.dumps({k: round(v, 4) if isinstance(v, float) else v for k, v in p.items()}),
             rule_n=int(topTe.sum()), rule_R=Te.R[topTe].mean(), rule_Ryr=Te.R[topTe].sum() / Y,
             test_IC=float(spearmanr(fit(cls, maker(cls, p), Tr[ALL].values, Tr.R.values, Tr.w.values).predict(Te[ALL].values)[topTe], Te.R.values[topTe]).correlation))
    for q in (0.2, 0.3, 0.4):
        sel = apply(cls, p, Tr, Te, q); r[f'q{q}_n'] = int(sel.sum()); r[f'q{q}_R'] = Te.R[sel].mean(); r[f'q{q}_Ryr'] = Te.R[sel].sum() / Y
        if q == 0.3: picks.append(Te[sel])
    res.append(r); print(wname, 'tuned', cls, objs, f'{time.time() - t_start:.0f}s', flush=True)
R = pd.DataFrame(res)

clsA, pA, objsA = tune(E); print('all-data tuning for CPCV:', clsA, objsA, pA, flush=True)
t0 = E.si.values * 1000 + 5; t1 = E.si.values * 1000 + 389; cp = []
for tri, tei, combo in cpcv(t0, t1, 6, 2, 1000):
    Trs = E.iloc[tri].reset_index(drop=True); Tes = E.iloc[tei].reset_index(drop=True); sel = apply(clsA, pA, Trs, Tes, 0.3)
    cp.append(dict(combo=str(combo), rule_tot=Tes.R[Tes.tier == 'TOP'].sum(), skip_tot=Tes.R[sel].sum()))
C = pd.DataFrame(cp); cshare = float((C.skip_tot >= C.rule_tot).mean())

P = pd.concat(picks); T = pd.concat([H2[H2.tier == 'TOP'], H1[H1.tier == 'TOP']])
mon = lambda D: D.groupby(D.day.dt.to_period('M')).usd.sum(); mp, mr = mon(P), mon(T)
prof = dict(skip=dict(trades=len(P), win=float((mp > 0).mean()), worst=float(mp.min()), total=float(P.usd.sum())),
            rule=dict(trades=len(T), win=float((mr > 0).mean()), worst=float(mr.min()), total=float(T.usd.sum())))
pd.set_option('display.width', 300)
print('\n=== walk-forward ===\n' + R.round(3).to_string(index=False))
print(f'\n=== CPCV q0.3 ({clsA}): skip total >= rule in {cshare:.0%} of 15; mean diff {(C.skip_tot - C.rule_tot).mean():+.2f}R ===')
print('monthly:', json.dumps(prof))
b = [bool((R['q0.3_Ryr'] >= R.rule_Ryr).all()), bool((R['q0.3_R'] > R.rule_R).all()), cshare >= 0.7,
     prof['skip']['win'] >= prof['rule']['win'] and prof['skip']['worst'] >= prof['rule']['worst'],
     bool(all((R[f'q{q}_Ryr'] >= R.rule_Ryr).all() and (R[f'q{q}_R'] > R.rule_R).all() for q in (0.2, 0.4)))]
verdict = dict(zip(['b1_total', 'b2_mean', 'b3_cpcv', 'b4_monthly', 'b5_neighbours'], b)); verdict['PASS'] = all(b)
print('verdict:', json.dumps(verdict))
R.to_csv('reports/ml/out/ml007_walkforward.csv', index=False); C.to_csv('reports/ml/out/ml007_cpcv.csv', index=False)
json.dump(dict(verdict=verdict, monthly=prof, cpcv_share=cshare, cpcv_model=clsA, cpcv_params=pA, cpcv_inner=objsA), open('reports/ml/out/ml007_summary.json', 'w'), indent=1)
print(f'runtime {time.time() - t_start:.0f}s')
