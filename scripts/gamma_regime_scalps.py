"""Dealer-gamma regime x scalp family (v22.515). Pre-registered before any result.
Mechanism: dealers short gamma hedge WITH the move (amplify intraday trends); long gamma hedge AGAINST it (dampen).
Regime (known before the open): prior trading day's SqueezeMetrics GEX, percentile rank within the prior 250 days;
LOW = rank < 1/3, HIGH = rank > 2/3. Secondary proxy: prior-day FRED VIX > 20 (LOW-gamma-like) vs < 15 (HIGH-gamma-like).
Families (trades already produced by the frozen v22.508 matrix and v22.509 WSGTA harnesses, 1.5 pt cost):
  MOM: ORB15/ORB30/IB/prior-day H/L breaks, opening drive, gap continuation, volume-spike continuation, WSGTA TREND/MOM200/ORB
  REV: failed ORB15/ORB30/IB/prior-day breaks (fade), VWAP-stretch FADE, WSGTA REGMA/FARMA/DBL
Unit = one DAY (mean net of that family's trades that day), so same-day trades are not treated as independent.
H-mom: MOM mean > 0 in LOW gamma, p<.05 in both DEV 2020-22 and VAL 2023-25.  H-rev: REV mean > 0 in HIGH gamma, same.
Also reported: the opposite regime, and the VIX proxy."""
import numpy as np, pandas as pd
from scipy import stats
M = pd.read_csv('reports/intraday_setup_matrix_trades.csv', parse_dates=['day']); M = M[M.rule.notna() & ~M.rule.str.startswith('TOD')]
W = pd.read_csv('reports/wsgta_trades_stop1atr.csv', parse_dates=['day'])
mom_m = ['ORB15 break (cont, 60m)', 'ORB30 break (cont, 60m)', 'IB (1st hour) break (cont, 60m)', 'Prior-day H/L break (cont, 60m)',
         'Opening drive 15m >.25ATR (cont to 11:00)', 'Gap >.3ATR (cont 09:30->10:30)', 'Volume spike bar >4x (cont, 15m)']
rev_m = ['ORB15 failed break (fade, 60m)', 'ORB30 failed break (fade, 60m)', 'IB failed break (fade, 60m)', 'Prior-day H/L failed break (fade, 60m)']
parts = [M[M.rule.isin(mom_m)].assign(fam='MOM', net=lambda x: x.gross_traded - 1.5),
         M[M.rule.isin(rev_m)].assign(fam='REV', net=lambda x: x.gross_traded - 1.5),
         M[M.rule.str.startswith('VWAP stretch')].assign(fam='REV', net=lambda x: -x.gross_traded - 1.5),
         W[W.setup.isin(['TREND', 'MOM200', 'ORB'])].assign(fam='MOM'), W[W.setup.isin(['REGMA', 'FARMA', 'DBL'])].assign(fam='REV')]
T = pd.concat([p[['day', 'fam', 'net']] for p in parts]); Dd = T.groupby(['fam', 'day']).net.mean().reset_index()
g = pd.read_csv('data/external_macro/squeezemetrics_dix_gex.csv', parse_dates=['date']).set_index('date').gex
rank = g.rolling(250).apply(lambda x: (x[:-1] < x[-1]).mean(), raw=True)
v = pd.read_csv('data/external_macro/fred_vixcls.csv', parse_dates=['observation_date']); v['VIXCLS'] = pd.to_numeric(v.VIXCLS, errors='coerce'); v = v.dropna().set_index('observation_date').VIXCLS
def prior(s, d):
    x = s[s.index < d]; return x.iloc[-1] if len(x) else np.nan
days = Dd.day.drop_duplicates(); R = pd.DataFrame({'day': days, 'grank': [prior(rank, d) for d in days], 'vix': [prior(v, d) for d in days]})
Dd = Dd.merge(R, on='day'); Dd['blk'] = Dd.day.dt.year.map(lambda y: 'DEV' if y <= 2022 else ('VAL' if y <= 2025 else 'F26'))
Dd['gamma'] = np.where(Dd.grank < 1 / 3, 'LOW', np.where(Dd.grank > 2 / 3, 'HIGH', 'MID')); Dd.loc[Dd.grank.isna(), 'gamma'] = 'NA'
Dd['vixreg'] = np.where(Dd.vix > 20, 'VIX>20', np.where(Dd.vix < 15, 'VIX<15', 'VIX15-20'))
def line(x, lab):
    return f'{lab:34s} ' + ' | '.join(f"{b}: n={len(y):4d} {y.net.mean():+6.2f} p={stats.ttest_1samp(y.net, 0).pvalue if len(y) > 2 else np.nan:.3f}" for b, y in x.groupby('blk'))
for fam in ['MOM', 'REV']:
    print(f'== {fam} (unit = day)')
    for r in ['LOW', 'MID', 'HIGH']: print(line(Dd[(Dd.fam == fam) & (Dd.gamma == r)], f'  gamma {r}'))
    for r in ['VIX>20', 'VIX15-20', 'VIX<15']: print(line(Dd[(Dd.fam == fam) & (Dd.vixreg == r)], f'  {r}'))
Dd.to_csv('reports/gamma_regime_scalps_days.csv', index=False)
