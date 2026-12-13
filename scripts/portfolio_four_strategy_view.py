"""Portfolio view (v22.440): H_S hybrid, Monday-RTH, MNQ_CAA1 (filtered), MNQ_MDEHV1 on the common 2021-2025 window. No component selection:
all 4 shown, all subsets reported, equal-risk weights (inverse monthly-P&L std) fixed by rule, 1 contract base sizes, gross of the small costs already in each log."""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd, itertools
def monthly(s): return s.groupby(s.index.to_period('M')).sum()
R='reports/'
hs=pd.read_csv(R+'hs_calibrated_hybrid_trade_log_2021_2025.csv',parse_dates=['exit_date']).set_index('exit_date').gross_usd
mo=pd.concat([pd.read_csv(R+'monday_rth_strategy_trade_log.csv'),pd.read_csv(R+'monday_rth_strategy_2025_holdout_trade_log.csv')])
mo=mo.assign(d=pd.to_datetime(mo.date)).set_index('d').net_pts_MEDIUM*2.0
ca=pd.read_csv(R+'mnq_caa1_filtered_trade_log_2020_2025.csv',parse_dates=['trade_date']).set_index('trade_date').net_pnl_usd
md=pd.read_csv(R+'mnq_multiday_highvol_trade_log_2020_2025.csv')
md=md.assign(d=pd.to_datetime(md.exit_date)).set_index('d').net_pnl_usd
S={"H_S":hs,"MonRTH":mo,"CAA1f":ca,"MDEHV1":md}
idx=pd.period_range('2021-01','2025-12',freq='M')
M=pd.DataFrame({k:monthly(v).reindex(idx).fillna(0.0) for k,v in S.items()})
print("monthly P&L totals ($, 1-contract-ish):"); print(M.sum().round(0).to_string())
print("monthly P&L correlation:"); print(M.corr().round(2).to_string())
w=1/M.std(); w=w/w.sum()*len(w)   # equal-risk weights by inverse monthly std, fixed by rule
print("equal-risk weights:",w.round(2).to_dict())
def rep(cols,ww):
    p=(M[cols]*ww[cols]).sum(axis=1); eq=p.cumsum(); dd=(eq-eq.cummax()).min()
    return p.sum(),p.mean()/p.std(),int((p<0).sum()),dd,p.min()
print(f"{'subset':28s} {'total':>8s} {'sharpe_m':>8s} {'loseMo':>6s} {'maxDD':>8s} {'worstMo':>8s}")
for r in range(1,5):
    for cols in itertools.combinations(M.columns,r):
        cols=list(cols); t=rep(cols,w); print(f"{'+'.join(cols):28s} {t[0]:8.0f} {t[1]:8.2f} {t[2]:3d}/60 {t[3]:8.0f} {t[4]:8.0f}")
