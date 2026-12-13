"""ML-003 per reports/ml/PREREG_ML003.md: does the P1 meta-model add anything beyond the ODM1 rule?"""
import json, sys, time
sys.path.insert(0, '.')
import numpy as np, pandas as pd
from scipy.stats import spearmanr

from engine.ml import data
from engine.ml.cv import cpcv, purged_kfold
from engine.ml.features import ALL
from engine.ml.pipeline import build_events, fit, label, models, oof_and_threshold

RISKS = [60, 120]; K = 2.0; OPEN = ['open5', 'open5_rank']
rng = np.random.default_rng(3); t_start = time.time()
S = data.sessions(); cbp = data.cost_bp()
P = {era: build_events(S[era], era).query("prim == 'P1'").sort_values('si').reset_index(drop=True) for era in 'AB'}
mean = lambda x: float(np.mean(x)) if len(x) else float('nan')
rows, imp_rows, cp_rows = [], [], []
for risk in RISKS:
    sb = data.risk_to_bp(risk)
    L = {era: label(P[era], S[era], sb, K, cbp) for era in 'AB'}
    for tr, te in (('A', 'B'), ('B', 'A')):
        Tr, Te = L[tr], L[te]
        for mname, mk in models().items():
            res = dict(risk=risk, train=tr, model=mname, all_R=mean(Te.R), odm1_R=mean(Te.R[Te.odm1]), odm1_n=int(Te.odm1.sum()))
            for tag, cols in (('full', ALL), ('open', OPEN)):
                _, th = oof_and_threshold(mname, mk, Tr, cols)
                if th is None:
                    res[f'{tag}_R'] = float('nan'); res[f'{tag}_n'] = 0; continue
                pred = fit(mname, mk, Tr[cols].values, Tr.R.values, Tr.w.values).predict(Te[cols].values)
                sel = pred > th
                res[f'{tag}_R'] = mean(Te.R[sel]); res[f'{tag}_n'] = int(sel.sum())
                if tag == 'full':
                    res['in_odm1_R'] = mean(Te.R[sel & Te.odm1]); res['in_odm1_n'] = int((sel & Te.odm1).sum())
                    res['out_odm1_R'] = mean(Te.R[sel & ~Te.odm1]); res['out_odm1_n'] = int((sel & ~Te.odm1).sum())
                    res['overlap'] = float((sel & Te.odm1).sum() / max(sel.sum(), 1))
            rows.append(res)
        print(f'${risk} train {tr} done ({time.time()-t_start:.0f}s)', flush=True)
    # importance (GBM, training era = each era), on purged OOF folds
    for era in 'AB':
        Tr = L[era]; X, y, w = Tr[ALL].values, Tr.R.values, Tr.w.values
        t0 = Tr.si.values * 1000 + Tr.e.values; t1 = Tr.si.values * 1000 + Tr.x.values
        base_ic, drop = [], {f: [] for f in ALL}; mk = models()['GBM']
        for tri, tei in purged_kfold(t0, t1, 5, 1000):
            m = fit('GBM', mk, X[tri], y[tri], w[tri]); ic = spearmanr(m.predict(X[tei]), y[tei])[0]; base_ic.append(ic)
            for j, f in enumerate(ALL):
                for _ in range(5):
                    Xp = X[tei].copy(); Xp[:, j] = rng.permutation(Xp[:, j]); drop[f].append(ic - spearmanr(m.predict(Xp), y[tei])[0])
        for j, f in enumerate(ALL):
            sfi = []
            for tri, tei in purged_kfold(t0, t1, 5, 1000):
                m = fit('GBM', mk, X[tri][:, [j]], y[tri], w[tri]); sfi.append(spearmanr(m.predict(X[tei][:, [j]]), y[tei])[0])
            imp_rows.append(dict(risk=risk, era=era, feature=f, mda=np.mean(drop[f]), mda_se=np.std(drop[f]) / np.sqrt(len(drop[f])), sfi=np.nanmean(sfi), oof_ic=np.mean(base_ic)))
        # CPCV within the era
        for mname, mk in models().items():
            for tri, tei, combo in cpcv(t0, t1, 6, 2, 1000):
                Trs = Tr.iloc[tri].reset_index(drop=True); Tes = Tr.iloc[tei]
                _, th = oof_and_threshold(mname, mk, Trs, ALL)
                if th is None:
                    cp_rows.append(dict(risk=risk, era=era, model=mname, combo=str(combo), diff=np.nan, vs_odm1=np.nan)); continue
                pred = fit(mname, mk, Trs[ALL].values, Trs.R.values, Trs.w.values).predict(Tes[ALL].values); sel = pred > th
                cp_rows.append(dict(risk=risk, era=era, model=mname, combo=str(combo), sel_R=mean(Tes.R[sel]),
                                    diff=mean(Tes.R[sel]) - mean(Tes.R), vs_odm1=mean(Tes.R[sel]) - mean(Tes.R[Tes.odm1])))
        print(f'${risk} importance + CPCV done ({time.time()-t_start:.0f}s)', flush=True)

R = pd.DataFrame(rows); I = pd.DataFrame(imp_rows); C = pd.DataFrame(cp_rows)
pd.set_option('display.width', 250)
print('\n=== test-era comparisons (net R per trade) ===')
print(R.round(3).to_string(index=False))
print('\n=== CPCV within era: share of 15 splits where FULL beats unfiltered / beats ODM1 rule ===')
print(C.groupby(['risk', 'era', 'model']).agg(beats_all=('diff', lambda s: (s > 0).mean()), beats_odm1=('vs_odm1', lambda s: (s > 0).mean()),
                                              mean_diff=('diff', 'mean'), mean_vs_odm1=('vs_odm1', 'mean')).round(3).to_string())
print('\n=== GBM importance, top 8 by MDA (drop in OOF Spearman IC) ===')
for (risk, era), g in I.groupby(['risk', 'era']):
    g = g.sort_values('mda', ascending=False)
    print(f"${risk} era {era} (OOF IC {g.oof_ic.iloc[0]:+.3f}): " + ', '.join(f"{r.feature} {r.mda:+.3f}/{r.sfi:+.3f}" for r in g.head(8).itertuples()))
verdict = {}
for mname in ('LIN', 'GBM'):
    g = R[R.model == mname]
    c1 = bool((g.full_R > g.odm1_R).all()); c2 = int((g.full_R > g.open_R).sum()) >= 3
    c3 = bool((g.in_odm1_R > g.odm1_R).all())
    cc = C[C.model == mname].groupby(['risk', 'era'])['diff'].apply(lambda s: (s > 0).mean()); c4 = bool((cc >= 0.8).all())
    verdict[mname] = dict(c1_beats_odm1_all4=c1, c2_beats_open_only_3of4=c2, c3_within_odm1=c3, c4_cpcv80=c4, PASS=bool(c1 and c2 and c3 and c4))
print('\nverdict:', json.dumps(verdict, indent=1))
R.to_csv('reports/ml/out/ml003_compare.csv', index=False); I.to_csv('reports/ml/out/ml003_importance.csv', index=False); C.to_csv('reports/ml/out/ml003_cpcv.csv', index=False)
print(f'runtime {time.time()-t_start:.0f}s')
