"""Robustness of the single 'informative' D2N cell (breakdown-day range/ATR high). Frozen definition before this run: prange = (profile high - profile low)/ATR of the breakdown day.
Checks: continuous rank correlation per block; cut variants (top 1/3 [original], top 40%, top 50%, top 25%; cutoffs computed causally = expanding quantile of prior signals, min 20, to remove full-sample look-ahead); by year; equal vs skip-the-rest economics."""
import sys; sys.path.insert(0,'.')
from datetime import date
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_combined_design_audit import build_signals
log=pd.read_csv('reports/mbo_d2n_trade_log_full_2020_2026.csv',parse_dates=['breakdown_date','entry_date']); rows=[]
for y in range(2020,2026):
    m=load_continuous_front_month(start=date(y,1,1),end=date(y,12,31)); _,prof=build_signals(build_corrected_ohlc_profile(m)); prof=prof.set_index('date_only')
    for _,r in log[log.entry_date.dt.year==y].iterrows():
        pr=prof.loc[r.breakdown_date.date()]; rows.append(dict(date=r.entry_date,pnl=r.net_pts,pr=(pr['high']-pr['low'])/pr['atr']))
df=pd.DataFrame(rows).sort_values('date').reset_index(drop=True); df['yr']=df.date.dt.year
for nm,(lo,hi) in {'DEV':(2020,2022),'VAL':(2023,2025)}.items():
    b=df[(df.yr>=lo)&(df.yr<=hi)]; rho,p=spearmanr(b.pr,b.pnl); print(nm,'n',len(b),'spearman rho %.3f p=%.3f'%(rho,p))
# causal expanding cutoff
for q in (0.75,0.67,0.6,0.5):
    thr=df.pr.expanding(20).quantile(q).shift(1); sel=df[df.pr>=thr]; rest=df[(df.pr<thr)]
    def s(x): 
        r=block_bootstrap_mean(x.pnl.values,block_size=3,n_bootstrap=2000,seed=0) if len(x)>=8 else None
        return 'n=%3d mean %+6.1f win %.2f p=%s'%(len(x),x.pnl.mean(),(x.pnl>0).mean(),'%.3f'%r.p_value if r else 'na')
    print('causal cut q=%.2f | HIGH  DEV %s | VAL %s || rest DEV %s | VAL %s'%(q,s(sel[sel.yr<=2022]),s(sel[sel.yr>=2023]),s(rest[rest.yr<=2022]),s(rest[rest.yr>=2023])))
print('HIGH tercile-by-year (full-sample tercile, descriptive):'); hi=df[df.pr>=df.pr.quantile(2/3)]
print(hi.groupby('yr').pnl.agg(['count','mean']).round(1).T.to_string()); print('rest by year:'); print(df[df.pr<df.pr.quantile(2/3)].groupby('yr').pnl.agg(['count','mean']).round(1).T.to_string())
