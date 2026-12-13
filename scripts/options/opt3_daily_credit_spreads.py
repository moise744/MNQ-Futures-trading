"""OPT-3 per reports/options/PREREG_OPT3_DAILY_CREDIT_SPREADS.md (model prices, DATA-LIMITED)."""
import sys
sys.path.insert(0, 'scripts/options')
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
from opt_common import bs

p = pd.read_csv('data/options_snapshots/fred_SP500.csv', parse_dates=[0], na_values='.').dropna(); p.columns = ['d', 'px']; p = p.set_index('d').px
def v(f):
    x = pd.read_csv(f); x['d'] = pd.to_datetime(x.DATE, format='%m/%d/%Y'); return x.set_index('d').CLOSE
D = pd.DataFrame(dict(px=p)).join(v('data/options_snapshots/VIX1D_live.csv').rename('v1'), how='inner')
D['nx'] = D.px.shift(-1); D = D[D.index >= '2023-04-24'].dropna(subset=['nx'])
FEE = 0.0065
SPEC = {'IC1': [('P', -1.0, -1), ('P', -2.0, +1), ('C', 1.0, -1), ('C', 2.0, +1)],
        'IC2': [('P', -0.5, -1), ('P', -1.5, +1), ('C', 0.5, -1), ('C', 1.5, +1)],
        'PS1': [('P', -1.0, -1), ('P', -2.0, +1)], 'CS1': [('C', 1.0, -1), ('C', 2.0, +1)]}


def run(kappa, hs):
    out = {k: [] for k in SPEC}
    for t, r in D.iterrows():
        F = r.px / 10; ST = r.nx / 10; s = kappa * r.v1 / 100; EM = s * F * np.sqrt(1 / 252)
        for k, legs in SPEC.items():
            credit = 0.0; pay = 0.0; Ks = []
            for cp, m, side in legs:
                K = round(F + m * EM); Ks.append((cp, K, side))
                mp = bs(F, K, 1 / 252, s, cp); sl = max(hs * mp, 0.02)
                px = max(mp - sl, 0.0) if side < 0 else mp + sl
                credit += -side * px - FEE
                pay += side * (max(ST - K, 0) if cp == 'C' else max(K - ST, 0))
            puts = sorted(K for cp, K, _ in Ks if cp == 'P'); calls = sorted(K for cp, K, _ in Ks if cp == 'C')
            width = max((puts[1] - puts[0]) if puts else 0, (calls[1] - calls[0]) if calls else 0)
            ml = width - credit
            if width <= 0 or ml <= 0: continue
            out[k].append(dict(d=t, R=(credit + pay) / ml, usd=(credit + pay) * 100, ml=ml * 100, credit=credit * 100))
    return {k: pd.DataFrame(v).set_index('d') for k, v in out.items()}


base = run(0.92, 0.05); st1 = run(0.85, 0.05); st2 = run(0.92, 0.10); hi = run(1.00, 0.05)
pv, rows = [], []
for k, X in base.items():
    dv, te = X[X.index <= '2024-12-31'], X[X.index >= '2025-01-01']
    p_ = stats.ttest_1samp(te.R, 0, alternative='greater').pvalue; pv.append(p_)
    eq = X.usd.cumsum(); r_ = (X.usd <= 0).astype(int); lr = r_.groupby((r_ == 0).cumsum()).sum().max(); mo = X.usd.groupby(X.index.to_period('M')).sum()
    rows.append(dict(k=k, n=len(X), dev=dv.R.mean(), test=te.R.mean(), p=p_, k085=st1[k].R.mean(), hs10=st2[k].R.mean(), k100=hi[k].R.mean(),
                     win_day=(X.usd > 0).mean(), avg_win=X.usd[X.usd > 0].mean(), avg_loss=X.usd[X.usd < 0].mean(), worst=X.usd.min(),
                     run=lr, maxdd=(eq - eq.cummax()).min(), win_mo=(mo > 0).mean(), usd_mo=mo.mean(), maxloss=X.ml.median(), credit=X.credit.median()))
R = pd.DataFrame(rows); R['holm'] = multipletests(pv, method='holm')[1]
R['PASS'] = (R.dev > 0) & (R.test > 0) & (R.holm < .05) & ((R.k085 > 0) | (R.hs10 > 0))
pd.set_option('display.width', 250); print(f"days {len(D)} ({D.index.min():%Y-%m-%d} -> {D.index.max():%Y-%m-%d})")
print(R.round(3).to_string(index=False))
for k, X in base.items():
    print(k, 'by year $:', X.usd.groupby(X.index.year).sum().round(0).astype(int).to_dict())
