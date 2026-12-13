"""OPT-2 per reports/options/PREREG_OPT2_NANOS_ATM_SYSTEMATIC.md."""
import json, sys
sys.path.insert(0, 'scripts/options')
import numpy as np, pandas as pd
from opt_common import bs

p = pd.read_csv('data/options_snapshots/fred_SP500.csv', parse_dates=[0], na_values='.').dropna(); p.columns = ['d', 'px']; p = p.set_index('d').px
def v(f):
    x = pd.read_csv(f); x['d'] = pd.to_datetime(x.DATE, format='%m/%d/%Y'); return x.set_index('d').CLOSE
D = pd.DataFrame(dict(px=p)).join(v('data/options_snapshots/VIX1D_live.csv').rename('v1'), how='inner').join(v('data/options_snapshots/VIX_live.csv').rename('vix'), how='inner')
D['ret'] = D.px.pct_change(); D['ma20'] = D.px.rolling(20).mean(); D['ratio'] = D.v1 / D.vix
D['rq'] = D.ratio.shift(1).rolling(120, min_periods=60).quantile(1 / 3)
D['nx'] = D.px.shift(-1); D = D[D.index >= '2023-04-24'].dropna(subset=['nx'])
fee = 0.115


def run(kappa, hs):
    rows = []
    for t, r in D.iterrows():
        F = r.px / 10; K = round(F); ST = r.nx / 10; s = kappa * r.v1 / 100
        c = bs(F, K, 1 / 252, s, 'C') * (1 + hs) + fee; pt = bs(F, K, 1 / 252, s, 'P') * (1 + hs) + fee
        pc, pp = max(ST - K, 0) - c, max(K - ST, 0) - pt
        rows.append(dict(d=t, C=pc, P=pp, S=pc + pp, cc=c, cp=pt, cs=c + pt, cheap=r.ratio < r.rq if not np.isnan(r.rq) else False,
                         down=r.ret <= -0.01, up=r.px > r.ma20 if not np.isnan(r.ma20) else np.nan, big=abs(r.ret) >= 0.015))
    X = pd.DataFrame(rows).set_index('d')
    X['T'] = np.where(X.up == True, X.C, X.P); X['cT'] = np.where(X.up == True, X.cc, X.cp)
    strat = {'C_ALL': (X.C, X.cc, X.index == X.index), 'P_ALL': (X.P, X.cp, X.index == X.index), 'STR_ALL': (X.S, X.cs, X.index == X.index),
             'C_CHEAP': (X.C, X.cc, X.cheap.values), 'STR_CHEAP': (X.S, X.cs, X.cheap.values), 'C_DOWN': (X.C, X.cc, X.down.values),
             'TREND': (X['T'], X['cT'], X.up.notna().values), 'STR_BIG': (X.S, X.cs, X.big.values)}
    return X, strat


# boundary: today's snapshot ATM XSP 1-day call (K 770, F 770.40, ask 2.37) vs model at kappa 1.16 and VIX1D 12.08
print('boundary: model ATM call (per XSP share) at kappa 1.16:', round(bs(770.40, 770, 1 / 252, 1.16 * 0.1208, 'C'), 2), ' real snapshot bid/ask 2.32/2.37')
out = {}
rng = np.random.default_rng(0)
for kappa, hs in ((1.16, 0.05), (1.16, 0.10), (1.00, 0.05)):
    X, strat = run(kappa, hs); res = {}
    for nm, (pnl, cost, m) in strat.items():
        m = np.asarray(m, bool); s = pd.Series(np.asarray(pnl)[m], index=X.index[m]); cst = pd.Series(np.asarray(cost)[m], index=X.index[m])
        dev, test = s[s.index < '2025-01-01'], s[s.index >= '2025-01-01']
        bs_ = rng.choice(test.values, (5000, len(test))).mean(1) if len(test) else np.array([np.nan])
        run_ = mx = 0
        for x in test.values:
            run_ = run_ + 1 if x <= 0 else 0; mx = max(mx, run_)
        res[nm] = dict(n_dev=len(dev), ev_dev=dev.mean(), n_test=len(test), ev_test=test.mean(), ev_pct_test=(test / cst[test.index]).mean(),
                       cost_avg=cst.mean(), win_test=(test > 0).mean(), avg_win=test[test > 0].mean(), avg_loss=test[test <= 0].mean(),
                       p_test=float((bs_ <= 0).mean()), streak=mx)
    R = pd.DataFrame(res).T
    if (kappa, hs) == (1.16, 0.05):
        ps = R.p_test.values.astype(float); o = np.argsort(ps); hm = np.empty(len(ps)); hm[o] = np.minimum(np.maximum.accumulate(ps[o] * (len(ps) - np.arange(len(ps)))), 1); R['holm'] = hm
    print(f'\n=== kappa {kappa}, half-spread {hs:.0%} ===\n' + R.astype(float).round(3).to_string()); out[f'k{kappa}_hs{hs}'] = R.astype(float).round(4).to_dict('index')
json.dump(out, open('reports/options/opt2_results.json', 'w'), indent=1)
