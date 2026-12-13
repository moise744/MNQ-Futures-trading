"""Cross-asset portfolio view: the four MNQ strategies (H_S hybrid, MNQ_CAA1 filtered, MNQ_MDEHV1, D2N) + the FX static 3-factor sleeve
(carry incl. income, momentum, value; equal weight; from FX-Majors-trading MACRO-26). Common window 2021-01..2025-12 (H_S hybrid starts 2021).
Rule fixed in advance (no selection): each stream is scaled to unit risk by its own monthly std (inverse-std weights), streams combined equally;
ALL subsets reported. Purpose: does a cross-asset, structurally different return source diversify the MNQ book? (correlations, Sharpe, losing months)."""
import itertools
import numpy as np, pandas as pd

R = r'C:\Users\USER\Desktop\MNQ-Futures-trading\reports\\'
idx = pd.period_range('2021-01', '2025-12', freq='M')


def load(path, col, mcol):
    d = pd.read_csv(R + path)
    s = pd.Series(d[col].values, index=pd.PeriodIndex(d[mcol], freq='M'))
    return s.groupby(level=0).sum().reindex(idx).fillna(0.0)


S = {'H_S': load('hs_calibrated_hybrid_monthly_pnl_2021_2025.csv', 'gross_usd', 'ym'),
     'CAA1f': load('mnq_caa1_filtered_monthly_pnl_2020_2025.csv', 'net_pnl_usd', 'month'),
     'MDEHV1': load('mnq_multiday_highvol_monthly_pnl_2020_2025.csv', 'net_pnl_usd', 'month'),
     'D2N': load('mbo_d2n_monthly_pnl_full.csv', 'net_usd', 'month')}
fx = pd.read_csv(r'C:\Users\USER\Desktop\FX-Majors-trading\reports\macro_fundamental\fx_static_factor_monthly_returns.csv', index_col=0, parse_dates=True)['STATIC3']
fx.index = fx.index.to_period('M')
S['FXsleeve'] = fx.reindex(idx).fillna(0.0)
M = pd.DataFrame(S)
print('active months:', (M != 0).sum().to_dict())
print('monthly correlation:\n', M.corr().round(2).to_string())
U = M / M.std()            # unit-risk streams (inverse-std weights)
mu = (M.mean() / M.std() * np.sqrt(12)).round(2).to_dict()
print('stand-alone annualised Sharpe (monthly):', mu)


def rep(cols):
    p = U[cols].mean(axis=1)
    eq = p.cumsum()
    return p.mean() / p.std() * np.sqrt(12), int((p < 0).sum()), (eq - eq.cummax()).min(), p.min()


print('%-34s %8s %7s %8s %8s' % ('subset', 'SR(ann)', 'loseMo', 'maxDD', 'worst'))
best = []
for r in range(1, 6):
    for cols in itertools.combinations(M.columns, r):
        t = rep(list(cols))
        best.append((t[0], '+'.join(cols), t))
for sr, nm, t in sorted(best, reverse=True)[:12]:
    print('%-34s %8.2f %4d/60 %8.2f %8.2f' % (nm, t[0], t[1], t[2], t[3]))
print('\nMNQ-only 4 vs MNQ-4 + FX sleeve:')
for nm, cols in [('MNQ 4', ['H_S', 'CAA1f', 'MDEHV1', 'D2N']), ('MNQ 4 + FX', ['H_S', 'CAA1f', 'MDEHV1', 'D2N', 'FXsleeve'])]:
    t = rep(cols)
    print('  %-12s SR %.2f  losing months %d/60  maxDD %.2f  worst %.2f' % (nm, t[0], t[1], t[2], t[3]))
