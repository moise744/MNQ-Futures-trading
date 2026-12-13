"""Volatility-risk-premium / complacency family (v22.446). Signals at VIX close, entry next trading day's close, H_S exit machinery (2xATR stop, arm/trail 1.0xATR, hold 5), MIN_GAP 5, unsized, cost 1.5.
VRP = VIX - 20d realized vol of MNQ daily closes (annualized %). P1 long when VRP >= its trailing-252d 80th pct; P2 long when VRP <= 0 (realized > implied);
P3 SHORT when VIX/VIX3M <= 0.85 (deep contango/complacency). Rule: mean>0 both blocks, p<.10 each, Holm(3)<.10."""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from engine.features.significance import block_bootstrap_mean
from scripts._va_common import *
from scripts.hs_fundamental_continuous_partial import holm
from scripts.hs_fundamental_broad_overlay import fred
d=pd.DatetimeIndex(dates); vix=fred("fred_vixcls.csv","VIXCLS").reindex(d).ffill(); vxv=fred("fred_vxvcls.csv","VXVCLS").reindex(d).ffill()
rv=pd.Series(cl,index=d).pct_change().rolling(20).std()*np.sqrt(252)*100
vrp=vix-rv; q80=vrp.rolling(252).quantile(0.8).shift(1); ratio=vix/vxv
sig={"P1":((vrp>=q80),1),"P2":((vrp<=0),1),"P3":((ratio<=0.85),-1)}
dev_end=pd.Timestamp("2022-12-31"); res={}
for k,(s,side) in sig.items():
    s=s.fillna(False).to_numpy(); out=[]; last=-99
    for i in range(260,n-7):
        if s[i] and i-last>=5:
            last=i; r=sim(i+1,side)
            if r: out.append(dict(entry=pd.Timestamp(dates[i+1]),exit=pd.Timestamp(dates[i+1+r[1]]),pts=r[0]-COST))
    t=pd.DataFrame(out); res[k]=t; print(f"\n{k}: n={len(t)}")
    for b,x in [("dev",t[t.exit<=dev_end]),("val",t[t.exit>dev_end]),("pool",t)]:
        rr_=block_bootstrap_mean(x.pts.tolist(),3); print(f"  {b:4s} n={len(x):3d} mean={x.pts.mean():+7.1f} win={100*(x.pts>0).mean():4.1f}% p={rr_.p_value:.3f}")
    print("  by year:",{y:(round(g.pts.mean(),1),len(g)) for y,g in t.groupby(t.entry.dt.year)})
ad=holm([block_bootstrap_mean(res[k].pts.tolist(),3).p_value for k in sig])
for k,a in zip(sig,ad):
    t=res[k]; dv=t[t.exit<=dev_end].pts; vl=t[t.exit>dev_end].pts
    ok=dv.mean()>0 and vl.mean()>0 and block_bootstrap_mean(dv.tolist(),3).p_value<.1 and block_bootstrap_mean(vl.tolist(),3).p_value<.1 and a<.1
    print(k,"holm",round(a,3),"PASSES" if ok else "fail")
