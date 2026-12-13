"""v23.130 MBS family per reports/PREREG_MBO_SCALP_FAMILY_V23_130.md. Discovery on 2020 only.
Usage: python scripts/mbo_scalp_family.py [--dry]   (--dry prints event counts only, no outcomes)"""
import glob, sys
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
DRY = '--dry' in sys.argv; W = 30; COST = 1.5; HS = (60, 180)
files = sorted(f for f in glob.glob('reports/_mbo_cache/sec_panel/2020-*.parquet'))     # 2026 never read here
feat_hist = {k: [] for k in ('F', 'L', 'W')}; events = []
for f in files:
    P = pd.read_parquet(f); day = f[-18:-8]
    lp = P.lp.ffill().values
    if np.isnan(lp).all(): continue
    roll = lambda c: P[c].rolling(W, min_periods=W).sum().values
    F = roll('bv') - roll('sv'); L = roll('lbv') - roll('lsv'); S = roll('swb') - roll('sws')
    Wd = (roll('canb') - roll('addb')) - (roll('cana') - roll('adda'))
    mv = lp - np.concatenate([np.full(W - 1, np.nan), lp[:-(W - 1)]])                    # 30 s price move to second t
    th = {k: (np.nanquantile(np.concatenate(v[-20:]), 0.99) if len(v) >= 20 else None) for k, v in feat_hist.items()}
    for k, arr in (('F', F), ('L', L), ('W', Wd)): feat_hist[k].append(np.abs(arr[~np.isnan(arr)]))
    if th['F'] is None: continue
    cond = {'M1': (np.abs(F) > th['F']) & (np.sign(mv) == np.sign(F)) & (mv != 0),
            'M2': (np.abs(F) > th['F']) & (np.abs(mv) <= 0.25),
            'M3': np.abs(L) > th['L'], 'M4': np.abs(S) >= 3, 'M5': np.abs(Wd) > th['W']}
    dirs = {'M1': np.sign(F), 'M2': -np.sign(F), 'M3': np.sign(L), 'M4': np.sign(S), 'M5': -np.sign(Wd)}
    n = len(lp)
    for h in HS:
        for m in cond:
            busy = -1
            for t in np.flatnonzero(np.nan_to_num(cond[m]).astype(bool)):
                if t <= busy or t + 1 + h >= n or dirs[m][t] == 0: continue
                e, x = lp[t + 1], lp[t + 1 + h]
                if np.isnan(e) or np.isnan(x): continue
                path = dirs[m][t] * (lp[t + 1:t + 2 + min(h, 60)] - e)
                events.append((m, h, day, t, dirs[m][t], dirs[m][t] * (x - e), np.nanmax(path), np.nanmin(path))); busy = t + h
E = pd.DataFrame(events, columns=['m', 'h', 'day', 't', 'dir', 'gross', 'mfe60', 'mae60'])
E['half'] = np.where(E.day < '2020-07-01', 'H1', 'H2'); E['net'] = E.gross - COST
print('days', len(files), '| events per cell:', E.groupby(['m', 'h']).size().to_dict())
print('events per trading day:', (E.groupby(['m', 'h']).size() / E.day.nunique()).round(1).to_dict())
if DRY: sys.exit()
rng = np.random.default_rng(130); rows, P_ = [], []
for (m, h), g in E.groupby(['m', 'h']):
    t_ = stats.ttest_1samp(g.net, 0); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
    pl = np.percentile([(rng.choice([-1, 1], len(g)) * g.gross * g.dir).mean() - COST for _ in range(200)], 95)   # random direction on same paths
    hv = g.groupby('half').net.mean()
    rows.append(dict(cell=f'{m} {h}s', n=len(g), gross=g.gross.mean(), net=g.net.mean(), H1=hv.get('H1'), H2=hv.get('H2'), win=(g.net > 0).mean(),
                     placebo95=pl, mfe60=g.mfe60.median(), mae60=g.mae60.median())); P_.append(p1)
R = pd.DataFrame(rows); R['holm'] = multipletests(P_, method='holm')[1]
R['PASS'] = (R.H1 > 0) & (R.H2 > 0) & (R.holm < .05) & (R.net > R.placebo95)
pd.set_option('display.width', 220); print(R.round(3).to_string(index=False))
E.to_csv('reports/mbo_scalp_family_events_2020.csv', index=False)
