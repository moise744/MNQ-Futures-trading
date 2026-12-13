"""[v22.443 sibling stress family W1 VIX>=30, W2 VIX>=trailing-252d 90th pct, W3 MNQ 5d return<=-5%; same machinery] VIX-spike mean reversion as a new independent MNQ strategy (v22.441). Signals from never-revised VIX/VXV closes; ENTRY ONE TRADING DAY LATER at that
day's close (VIX closes 16:15 ET, after the MNQ RTH close -> no lookahead), long MNQ, H_S exit machinery (2xATR stop, arm/trail 1.0xATR, hold 5), MIN_GAP 5.
Pre-registered 3: V1 VIX 1-day % change >= +15%; V2 VIX close > its trailing-20d mean + 2 std; V3. Unsized pts, cost 1.5.
Rule: both blocks (dev 2020-22 / val 2023-25) mean>0 with block-bootstrap p<.10 each, Holm(3)<.10."""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from engine.features.significance import block_bootstrap_mean
from scripts._va_common import *
from scripts.hs_fundamental_continuous_partial import holm
from scripts.hs_fundamental_broad_overlay import fred
vix=fred("fred_vixcls.csv","VIXCLS"); vxv=fred("fred_vxvcls.csv","VXVCLS")
d=pd.DatetimeIndex(dates)
V=vix.reindex(d).ffill(); X=vxv.reindex(d).ffill()
chg=V.pct_change(); z=(V-V.rolling(20).mean().shift(1))/V.rolling(20).std().shift(1)
p252=V.rolling(252).quantile(0.90).shift(1)
r5=pd.Series(cl).pct_change(5); r5.index=V.index
sig={"W1":(V>=30),"W2":(V>=p252),"W3":(r5<=-0.05)}
dev_end=pd.Timestamp("2022-12-31"); res={}
for k,s in sig.items():
    s=s.fillna(False).to_numpy(); out=[]; last=-99
    for i in range(141,n-7):
        if s[i] and i-last>=5:
            last=i; r=sim(i+1,1)     # enter at next day's close
            if r: out.append(dict(entry=pd.Timestamp(dates[i+1]),exit=pd.Timestamp(dates[i+1+r[1]]),pts=r[0]-COST))
    t=pd.DataFrame(out); res[k]=t; print(f"\n{k}: n={len(t)}")
    for b,x in [("dev",t[t.exit<=dev_end]),("val",t[t.exit>dev_end]),("pool",t)]:
        r=block_bootstrap_mean(x.pts.tolist(),3); print(f"  {b:4s} n={len(x):3d} mean={x.pts.mean():+7.1f} win={100*(x.pts>0).mean():4.1f}% p={r.p_value:.3f}")
    print("  by year:",{y:(round(g.pts.mean(),1),len(g)) for y,g in t.groupby(t.entry.dt.year)})
ad=holm([block_bootstrap_mean(res[k].pts.tolist(),3).p_value for k in sig])
for k,a in zip(sig,ad):
    t=res[k]; dv=t[t.exit<=dev_end].pts; vl=t[t.exit>dev_end].pts
    ok=dv.mean()>0 and vl.mean()>0 and block_bootstrap_mean(dv.tolist(),3).p_value<.1 and block_bootstrap_mean(vl.tolist(),3).p_value<.1 and a<.1
    print(k,"holm",round(a,3),"PASSES" if ok else "fail")
