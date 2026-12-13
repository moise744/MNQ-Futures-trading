"""CAA1-filtered joint robustness grid, per reports/PREREG_CAA1_JOINT_ROBUSTNESS_V23_41.md (2020-2025)."""
import itertools, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
import engine.live_signals as LS
from engine.corpus import load_continuous_front_month
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_range_rth_volatility_evidence_gathering import build_daily_overnight_range
full = load_continuous_front_month(roll_adjust=True); full = full[full.index < pd.Timestamp('2026-01-01', tz='UTC')]
rth = to_rth(full); rth['trade_date'] = rth.index.date
hi = rth.groupby('trade_date').high.max(); lo = rth.groupby('trade_date').low.min(); ds = sorted(hi.index)
rth['prior_day_high'] = rth.trade_date.map({ds[i]: hi[ds[i - 1]] for i in range(1, len(ds))})
rth['prior_day_low'] = rth.trade_date.map({ds[i]: lo[ds[i - 1]] for i in range(1, len(ds))})
rth['vol_ratio'] = rth.volume / rth.volume.rolling(20 * 390, min_periods=390).mean().shift(1)
o = build_daily_overnight_range(full, rth); o['a'] = o.overnight_range.shift(1).rolling(20).mean(); dr = o.overnight_range / o.a
c = rth.close.to_numpy(); td = rth.trade_date.to_numpy(); pos = {t: i for i, t in enumerate(rth.index)}
res = []
for tol, vq in itertools.product([0.05, 0.10, 0.15], [0.60, 2 / 3, 0.75]):
    LS.MNQ_TOLERANCE_FRACTION = tol; LS.MNQ_HIGH_VOLUME_TERCILE = vq
    ev = LS.find_absorption_tests_causal(rth, LS.mnq_caa1_causal_vol_threshold(rth['vol_ratio']))
    ev = ev[ev.test_dir != 0]
    for oc in (0.25, 1 / 3, 0.40):
        ot = dr.rolling(90, min_periods=90).quantile(oc).shift(1)
        t = pd.to_datetime(ev.trade_date); keep = (t.map(dr) <= t.map(ot)).to_numpy()
        E = ev[keep]
        for h in (10, 15, 20):
            out = []
            for ts, r in E.iterrows():
                i = pos[ts]
                if i + h < len(c) and td[i + h] == td[i]: out.append((ts.year, r.test_dir * (c[i + h] - c[i]) - 1.5))
            X = pd.DataFrame(out, columns=['y', 'net'])
            a, b = X[X.y <= 2022].net, X[X.y >= 2023].net
            res.append(dict(tol=tol, vq=round(vq, 3), oc=round(oc, 3), h=h, n=len(X), h1=a.mean(), h2=b.mean(), all=X.net.mean()))
    print('done tol', tol, 'vq', round(vq, 3), flush=True)
R = pd.DataFrame(res); R.to_csv('reports/caa1_joint_robustness_grid.csv', index=False)
reg = R[(R.tol == 0.10) & (R.vq == 0.667) & (R.oc == 0.333) & (R.h == 15)].iloc[0]
both = ((R.h1 > 0) & (R.h2 > 0)).mean()
print(f'\ncells {len(R)} | net-positive in BOTH halves: {both:.0%} | registered cell: n {reg.n}, mean {reg["all"]:+.2f} (H1 {reg.h1:+.2f}, H2 {reg.h2:+.2f}), rank {int((R["all"] > reg["all"]).sum()) + 1}/{len(R)}')
print(f'median cell mean {R["all"].median():+.2f} ({R["all"].median() / reg["all"]:.0%} of registered) | min {R["all"].min():+.2f} | max {R["all"].max():+.2f}')
for col in ('tol', 'vq', 'oc', 'h'): print(col, R.groupby(col)['all'].mean().round(2).to_dict())
ok = both >= .8 and (R['all'] > reg['all']).sum() > 0 and R['all'].median() >= .5 * reg['all']
print('ROBUSTNESS:', 'PASS' if ok else 'FAIL')
