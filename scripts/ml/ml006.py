"""ML-006 per reports/ml/PREREG_ML006.md: skip only the worst q of ODM1-T (TOP) days by ridge score. Databento only."""
import hashlib, json, os, pickle, sys, time
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd

from odm1t_levers import sim, net_bp, E0
from odm1t_mid_tier import tiers
from engine.ml import data
from engine.ml.cv import cpcv
from engine.ml.features import ALL, DayContext, features_at
from engine.ml.pipeline import fit, models, oof_and_threshold

t_start = time.time()
S = data.sessions()['B']; ctx = DayContext(S); rows = []
for t in tiers(S, 'B'):
    nb = net_bp(t, sim(t)); ep = t['a'][0][E0]
    rows.append(dict(day=t['day'], si=ctx.idx[t['day']], tier=t['tier'], R=nb / (0.25 * t['adr']), usd=nb / 1e4 * ep * 2.0, e=5, x=389, w=1.0,
                     **dict(zip(ALL, features_at(S, ctx, t['day'], 4, t['dir'])))))
E = pd.DataFrame(rows).sort_values('si').reset_index(drop=True)
assert len(E) == 895 and abs(E[E.tier == 'TOP'].R.mean() - 0.1355) < 5e-4
print(f'boundary OK: {len(E)} events, TOP mean R {E[E.tier == "TOP"].R.mean():+.4f}')
mk = models()['LIN']; Q = (0.2, 0.3, 0.4)


def scores(Tr, Te):
    """purged OOF predictions on Tr, and test predictions from a model fitted on all of Tr."""
    oof, _ = oof_and_threshold('LIN', mk, Tr, ALL)
    return oof, fit('LIN', mk, Tr[ALL].values, Tr.R.values, Tr.w.values).predict(Te[ALL].values)


yrs = lambda D: (D.day.max() - D.day.min()).days / 365.25
H1, H2 = E[E.day.dt.year <= 2022].reset_index(drop=True), E[E.day.dt.year >= 2023].reset_index(drop=True)
res, picks = [], []
for wname, Tr, Te in (('W1 20-22>23-25', H1, H2), ('W2 23-25>20-22', H2, H1)):
    oof, pt = scores(Tr, Te); topTr = Tr.tier.values == 'TOP'; topTe = Te.tier.values == 'TOP'; Y = yrs(Te)
    r = dict(walk=wname, rule_n=int(topTe.sum()), rule_R=Te.R[topTe].mean(), rule_Ryr=Te.R[topTe].sum() / Y)
    for q in Q:
        th = np.quantile(oof[topTr], q); sel = topTe & (pt > th)
        r[f'q{q}_n'] = int(sel.sum()); r[f'q{q}_R'] = Te.R[sel].mean(); r[f'q{q}_Ryr'] = Te.R[sel].sum() / Y
        if q == 0.3: picks.append(Te[sel].assign(walk=wname))
    thB = np.quantile(oof, 1 - topTr.mean()); selB = pt > thB                  # Arm B: free choice, same share as TOP
    r['B_n'] = int(selB.sum()); r['B_R'] = Te.R[selB].mean(); r['B_Ryr'] = Te.R[selB].sum() / Y; r['B_topshare'] = Te.tier[selB].eq('TOP').mean()
    res.append(r)
R = pd.DataFrame(res)

cp = []
t0 = E.si.values * 1000 + 5; t1 = E.si.values * 1000 + 389
for tri, tei, combo in cpcv(t0, t1, 6, 2, 1000):
    Trs = E.iloc[tri].reset_index(drop=True); Tes = E.iloc[tei].reset_index(drop=True)
    oof, pt = scores(Trs, Tes); top = Tes.tier.values == 'TOP'
    th = np.quantile(oof[Trs.tier.values == 'TOP'], 0.3); sel = top & (pt > th)
    cp.append(dict(combo=str(combo), rule_tot=Tes.R[top].sum(), skip_tot=Tes.R[sel].sum(), rule_mean=Tes.R[top].mean(), skip_mean=Tes.R[sel].mean()))
C = pd.DataFrame(cp); cshare = float((C.skip_tot >= C.rule_tot).mean())

# monthly profile, test halves pooled (one micro)
P = pd.concat(picks); T = pd.concat([H2[H2.tier == 'TOP'], H1[H1.tier == 'TOP']])
mon = lambda D: D.groupby(D.day.dt.to_period('M')).usd.sum()
mp, mr = mon(P), mon(T)
prof = dict(skip=dict(months=len(mp), win=float((mp > 0).mean()), worst=float(mp.min()), best=float(mp.max()), total=float(P.usd.sum()), trades=len(P)),
            rule=dict(months=len(mr), win=float((mr > 0).mean()), worst=float(mr.min()), best=float(mr.max()), total=float(T.usd.sum()), trades=len(T)))
yr = pd.DataFrame({'rule_R': T.groupby(T.day.dt.year).R.sum(), 'rule_n': T.groupby(T.day.dt.year).size(),
                   'skip_R': P.groupby(P.day.dt.year).R.sum(), 'skip_n': P.groupby(P.day.dt.year).size()})

pd.set_option('display.width', 250)
print('\n=== walk-forward (TOP rule vs skip-worst-q; Arm B free choice) ===\n' + R.round(3).to_string(index=False))
print(f'\n=== CPCV q0.3: skip total >= rule total in {cshare:.0%} of {len(C)} splits; mean diff per split {(C.skip_tot - C.rule_tot).mean():+.2f}R ===')
print(C.round(2).to_string(index=False))
print('\n=== by year (out-of-sample, total R) ===\n' + yr.round(2).to_string())
print('\n=== monthly (OOS pooled, 1 micro) ===\n' + json.dumps(prof, indent=1))
b = [bool((R['q0.3_Ryr'] >= R.rule_Ryr).all()), bool((R['q0.3_R'] > R.rule_R).all()), cshare >= 0.7,
     prof['skip']['win'] >= prof['rule']['win'] and prof['skip']['worst'] >= prof['rule']['worst'],
     bool(all((R[f'q{q}_Ryr'] >= R.rule_Ryr).all() and (R[f'q{q}_R'] > R.rule_R).all() for q in (0.2, 0.4)))]
verdict = dict(zip(['b1_total', 'b2_mean', 'b3_cpcv', 'b4_monthly', 'b5_neighbours'], b)); verdict['PASS'] = all(b)
print('\nverdict:', json.dumps(verdict))
os.makedirs('reports/ml/out', exist_ok=True)
R.to_csv('reports/ml/out/ml006_walkforward.csv', index=False); C.to_csv('reports/ml/out/ml006_cpcv.csv', index=False)
yr.to_csv('reports/ml/out/ml006_yearly.csv'); json.dump(dict(verdict=verdict, monthly=prof, cpcv_share=cshare), open('reports/ml/out/ml006_summary.json', 'w'), indent=1)

if verdict['PASS']:
    OUT = 'reports/ml/models/ML-006-SKIP30'; os.makedirs(OUT, exist_ok=True)
    oof, _ = oof_and_threshold('LIN', mk, E, ALL); th = float(np.quantile(oof[E.tier.values == 'TOP'], 0.3))
    m = fit('LIN', mk, E[ALL].values, E.R.values, E.w.values); pickle.dump(m, open(f'{OUT}/model.pkl', 'wb'))
    json.dump(dict(id='ML-006-SKIP30', frozen='2026-11-05', rule='take TOP (ODM1-T) days with prediction > threshold', threshold=th,
                   train='Databento MNQ 2020-2025 MID+TOP', features=ALL,
                   feature_code_sha256=hashlib.sha256(open('engine/ml/features.py', 'rb').read()).hexdigest(), verdict=verdict,
                   status='forward shadow only'), open(f'{OUT}/meta.json', 'w'), indent=1)
    print('frozen', OUT, 'threshold', th)
print(f'runtime {time.time() - t_start:.0f}s')
