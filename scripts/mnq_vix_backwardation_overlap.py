"""V3 overlap with H_S + concentration checks (v22.442). Nothing tuned."""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from scripts.mnq_vix_backwardation_diligence import events, COST
t=events(1.0)
hs=pd.read_csv('reports/hs_calibrated_hybrid_trade_log_2021_2025.csv',parse_dates=['entry_date','exit_date'])
# overlap: V3 trade window intersects an H_S open position
ov=[]
for _,r in t.iterrows():
    e=r.sig+pd.Timedelta(days=1); x=r.exit
    ov.append(bool(((hs.entry_date<=x)&(hs.exit_date>=e)).any()))
t["hs_open"]=ov
print("V3 trades overlapping an open H_S hybrid position:",sum(ov),"of",len(t)); print("mean pts overlap/non-overlap:",round(t[t.hs_open].pts.mean(),1),round(t[~t.hs_open].pts.mean(),1))
a=t.set_index("exit").pts*2.0; b=hs.set_index("exit_date").gross_usd
m=pd.concat([a.groupby(a.index.to_period("M")).sum(),b.groupby(b.index.to_period("M")).sum()],axis=1).fillna(0); m.columns=["V3","HS"]
print("monthly corr V3 vs H_S (2021-25):",round(m.corr().iloc[0,1],2))
s=t.pts.sort_values(ascending=False)
print("mean without top1/top2/top3 winners:",[round(s.iloc[k:].mean(),1) for k in (1,2,3)])
print("median:",round(t.pts.median(),1)," share of total from top3:",round(s.iloc[:3].sum()/s.sum(),2))
print("V3 total $/contract:",round(t.pts.sum()*2,0)," maxDD (trade-level):",round(((t.sort_values('exit').pts*2).cumsum()-(t.sort_values('exit').pts*2).cumsum().cummax()).min(),0))
