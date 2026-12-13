"""D2N conditioning diagnostic (2026-09-27): pre-registered causal entry-time features (all known at the 10:00 entry): breakdown CLV (already in rule), depth below prior VAL / ATR, entry-day gap (open vs prior RTH close)/ATR,
first-30-minute move (open->10:00 close)/ATR, prior-day range/ATR, weekday. Outcome = registered D2N exit (RTH close), net 1.5pt. 2020-2025 only (n=157: profile-based features unavailable for the 2026 reconstruction). 
Rule: bucket informative only if same-direction diff vs rest with block-bootstrap p<0.10 in BOTH DEV 2020-22 and VAL 2023-25."""
import sys,pickle; sys.path.insert(0,'.')
from datetime import date
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_daytrading_family import rth_days
from scripts.hs_combined_design_audit import build_signals
log=pd.read_csv('reports/mbo_d2n_trade_log_full_2020_2026.csv',parse_dates=['breakdown_date','entry_date']); rows=[]
for y in range(2020,2026):
    minute=load_continuous_front_month(start=date(y,1,1),end=date(y,12,31)); days=rth_days(minute); _,prof=build_signals(build_corrected_ohlc_profile(minute)); prof=prof.set_index('date_only')
    for _,r in log[log.entry_date.dt.year==y].iterrows():
        g=days.get(r.entry_date.date()); pr=prof.loc[r.breakdown_date.date()]
        prev=[d for d in days if d<r.entry_date.date()]; pc=days[max(prev)].close.iloc[-1] if prev else np.nan
        atr=pr['atr']; o=g.open.iloc[0]; rows.append(dict(date=r.entry_date,pnl=r.net_pts,dow=r.entry_date.dayofweek,clv=r.clv,depth=(pr['prior_val']-pr['close'])/atr,gap=(o-pc)/atr,m30=(r.entry-o)/atr,prange=(pr['high']-pr['low'])/atr))
df=pd.DataFrame(rows); print('n',len(df),'mean',df.pnl.mean().round(1))
for c in ('clv','depth','gap','m30','prange'): df[c+'_t']=pd.qcut(df[c].rank(method='first'),3,labels=['lo','mid','hi'])
df['dowg']=np.where(df.dow<=1,'MonTue',np.where(df.dow==2,'Wed','ThuFri'))
for f in ['clv_t','depth_t','gap_t','m30_t','prange_t','dowg']:
    for lev in df[f].dropna().unique():
        o=[]
        for lo,hi in ((2020,2022),(2023,2025)):
            b=df[(df.date.dt.year>=lo)&(df.date.dt.year<=hi)]; a=b[b[f]==lev].pnl.values; c=b[b[f]!=lev].pnl.values
            r=block_bootstrap_difference(a,c,block_size_a=3,block_size_b=3,n_bootstrap=2000,seed=0); o.append((len(a),r.point_estimate,r.p_value,a.mean()))
        same=o[0][1]*o[1][1]>0
        print('%-8s %-7s DEV n=%2d mean %+6.1f diff %+6.1f p=%.3f | VAL n=%2d mean %+6.1f diff %+6.1f p=%.3f %s'%(f,lev,o[0][0],o[0][3],o[0][1],o[0][2],o[1][0],o[1][3],o[1][1],o[1][2],'INFORMATIVE' if same and o[0][2]<.1 and o[1][2]<.1 else ''))
