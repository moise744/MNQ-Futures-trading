"""ML-005 per reports/ml/PREREG_ML005.md: ML-004 redone on Databento MNQ 2020-2025 only (walk-forward + CPCV),
then refit the forward-shadow ridge on all of 2020-2025 (retiring the CFD-trained ML-004 model)."""
import hashlib, json, os, pickle, sys, time
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd

from odm1t_levers import sim, net_bp
from odm1t_mid_tier import tiers
from engine.ml import data
from engine.ml.cv import cpcv
from engine.ml.features import ALL, DayContext, features_at
from engine.ml.pipeline import fit, models, oof_and_threshold

OPEN = ['open5', 'open5_rank']; t_start = time.time()
S = data.sessions()['B']; ctx = DayContext(S); rows = []
for t in tiers(S, 'B'):
    rows.append(dict(day=t['day'], si=ctx.idx[t['day']], tier=t['tier'], R=net_bp(t, sim(t)) / (0.25 * t['adr']), e=5, x=389, w=1.0,
                     **dict(zip(ALL, features_at(S, ctx, t['day'], 4, t['dir'])))))
E = pd.DataFrame(rows).sort_values('si').reset_index(drop=True)
print(f"Databento MNQ {E.day.min().date()} .. {E.day.max().date()}: {len(E)} MID/TOP events; TOP mean R {E[E.tier=='TOP'].R.mean():+.4f} "
      f"(ML-004 era B: 895 events, TOP +0.1355)")
print('ODM1-T (TOP rule) by year:', E[E.tier == 'TOP'].groupby(E.day.dt.year).R.agg(['mean', 'size']).round(3).to_dict('index'))

mean = lambda x: float(np.mean(x)) if len(x) else float('nan')
H1, H2 = E[E.day.dt.year <= 2022].reset_index(drop=True), E[E.day.dt.year >= 2023].reset_index(drop=True)
yrs = lambda D: (D.day.max() - D.day.min()).days / 365.25
res = []
for wname, Tr, Te in (('W1 20-22>23-25', H1, H2), ('W2 23-25>20-22', H2, H1)):
    top = Te.tier.values == 'TOP'
    for mname, mk in models().items():
        r = dict(walk=wname, model=mname, top_R=mean(Te.R[top]), top_Ryr=Te.R[top].sum() / yrs(Te), top_n=int(top.sum()))
        for tag, cols in (('full', ALL), ('open', OPEN)):
            _, th = oof_and_threshold(mname, mk, Tr, cols)
            if th is None: r[f'{tag}_R'] = np.nan; r[f'{tag}_Ryr'] = 0.0; r[f'{tag}_n'] = 0; continue
            sel = fit(mname, mk, Tr[cols].values, Tr.R.values, Tr.w.values).predict(Te[cols].values) > th
            r[f'{tag}_R'] = mean(Te.R[sel]); r[f'{tag}_Ryr'] = Te.R[sel].sum() / yrs(Te); r[f'{tag}_n'] = int(sel.sum())
        res.append(r)
cp = []
t0 = E.si.values * 1000 + 5; t1 = E.si.values * 1000 + 389
for mname, mk in models().items():
    for tri, tei, combo in cpcv(t0, t1, 6, 2, 1000):
        Trs = E.iloc[tri].reset_index(drop=True); Tes = E.iloc[tei]
        _, th = oof_and_threshold(mname, mk, Trs, ALL)
        if th is None: cp.append(dict(model=mname, vs_top=np.nan)); continue
        sel = fit(mname, mk, Trs[ALL].values, Trs.R.values, Trs.w.values).predict(Tes[ALL].values) > th
        cp.append(dict(model=mname, vs_top=mean(Tes.R[sel]) - mean(Tes.R[Tes.tier == 'TOP'])))
R = pd.DataFrame(res); C = pd.DataFrame(cp)
pd.set_option('display.width', 250)
print('\n=== walk-forward test halves (R per trade; R per year) ===\n' + R.round(3).to_string(index=False))
cs = C.groupby('model').vs_top.agg(share=lambda s: (s > 0).mean(), mean='mean')
print('\n=== CPCV 2020-25: FULL vs TOP rule ===\n' + cs.round(3).to_string())
verdict = {}
for m in ('LIN', 'GBM'):
    g = R[R.model == m]
    c = [bool((g.full_R > g.top_R).all()), bool((g.full_Ryr >= g.top_Ryr).all()), bool((g.full_R > g.open_R).all()), bool(cs.loc[m, 'share'] >= 0.7)]
    verdict[m] = dict(c1=c[0], c2=c[1], c3=c[2], c4=c[3], PASS=all(c))
print('\nverdict:', json.dumps(verdict))
R.to_csv('reports/ml/out/ml005_walkforward.csv', index=False); C.to_csv('reports/ml/out/ml005_cpcv.csv', index=False)

# forward-shadow model: ridge on all Databento 2020-2025 (retires the CFD-trained ML-004-LIN)
OUT = 'reports/ml/models/ML-005-LIN'; os.makedirs(OUT, exist_ok=True)
mk = models()['LIN']; _, th = oof_and_threshold('LIN', mk, E, ALL); m = fit('LIN', mk, E[ALL].values, E.R.values, E.w.values)
pickle.dump(m, open(f'{OUT}/model.pkl', 'wb'))
pred = m.predict(E[ALL].values)
E[['day', 'tier', 'R']].assign(take=pred > th, pred=pred).to_csv(f'{OUT}/in_sample_days.csv', index=False)
json.dump(dict(id='ML-005-LIN', frozen='2026-11-04', train='Databento MNQ 2020-2025 RTH, MID+TOP opening-move days (owner rule v24.5: Databento only)',
               label='ODM1-T trade R', features=ALL, threshold=None if th is None else float(th),
               feature_code_sha256=hashlib.sha256(open('engine/ml/features.py', 'rb').read()).hexdigest(),
               ml005_verdict=verdict, status='forward shadow only; status per ML-005 verdict'), open(f'{OUT}/meta.json', 'w'), indent=1)
print(f'\nshadow model ML-005-LIN frozen: threshold {th}; in-sample take rate {(pred > th).mean():.0%} (in-sample, not evidence); runtime {time.time()-t_start:.0f}s')
