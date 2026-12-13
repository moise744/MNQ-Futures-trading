"""v24.8b descriptive: ML-005 vs the ODM1-T rule month by month (Databento only; same selections as ml005_yearly.py:
out-of-sample walk-forward picks for 2020-25, the frozen model for Jan-May 2026). $ = one MNQ micro."""
import sys; sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
src = open('scripts/ml/ml005_yearly.py', encoding='utf-8').read().split('\ndef agg(g):')[0]
exec(compile(src, 'ml005_yearly', 'exec'))
H['ml'] = oos.values; F['ml'] = f26
A = pd.concat([H, F], ignore_index=True); A['m'] = A.day.dt.to_period('M')
months = pd.period_range('2020-07', '2026-05', freq='M')
rule = A[A.tier == 'TOP'].groupby('m').usd.sum().reindex(months); ml = A[A.ml].groupby('m').usd.sum().reindex(months)
nr = A[A.tier == 'TOP'].groupby('m').size().reindex(months).fillna(0); nm = A[A.ml].groupby('m').size().reindex(months).fillna(0)
T = pd.DataFrame(dict(rule_usd=rule, rule_trades=nr, ml_usd=ml, ml_trades=nm)); T.index = T.index.astype(str)
T.to_csv('reports/ml/out/ml005_monthly.csv')
for name, s, n in (('ODM1-T rule', rule, nr), ('ML model', ml, nm)):
    t = s[n > 0]
    print(f"{name}: months with trades {len(t)}/{len(months)}, winning {(t > 0).sum()} ({(t > 0).mean():.0%}), losing {(t < 0).sum()}, "
          f"no trade {int((n == 0).sum())}, best ${t.max():,.0f}, worst ${t.min():,.0f}, average traded month ${t.mean():,.0f}")
    g = pd.DataFrame({'y': [p.year for p in months], 'mo': [p.month for p in months], 'v': s.values, 'n': n.values})
    grid = g.pivot(index='y', columns='mo', values='v')
    print(grid.round(0).to_string(na_rep='.'))
