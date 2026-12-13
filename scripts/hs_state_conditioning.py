"""Which market STATE makes the value-area breakdown reversion work? (v22.439) Population: EVERY close below prior VAL (no MIN_GAP thinning,
overlap ignored -- per-trade means only), H_S exit machinery (2xATR stop, arm/trail 1.0xATR, hold 5), unsized pts, cost 1.5.
PRE-REGISTERED 4 binary states at signal close: above200, nearhigh (drawdown from 252d high <5%), up20 (20d return>0),
hivol (20d realized vol above trailing-120d median). Test mean(state=1)-mean(state=0), block bootstrap, dev/val same sign p<.10 and Holm(4)<.10."""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from engine.features.significance import block_bootstrap_difference
from scripts._va_common import *
from scripts.hs_fundamental_continuous_partial import holm
dc=pd.Series(cl).diff(); vol=dc.rolling(20).std(ddof=1).shift(1); vmed=vol.rolling(120).median().shift(1)
rows=[]
for i in range(200,n-6):
    if cl[i]<val[i-1]:
        r=sim(i,1)
        if not r: continue
        rows.append(dict(entry=pd.Timestamp(dates[i]),exit=pd.Timestamp(dates[i+r[1]]),pts=r[0]-COST,
            above200=cl[i]>np.mean(cl[i-200:i]),nearhigh=cl[i]>=0.95*np.max(cl[max(0,i-252):i+1]),up20=cl[i]>cl[i-20],
            hivol=bool(vol.iloc[i]>vmed.iloc[i]) if not np.isnan(vmed.iloc[i]) else np.nan))
T=pd.DataFrame(rows).dropna().reset_index(drop=True); T["hivol"]=T.hivol.astype(bool)
dev_end=pd.Timestamp("2022-12-31")
print("n",len(T),"mean pts",round(T.pts.mean(),1))
states=["above200","nearhigh","up20","hivol"]; R={}
for s in states:
    R[s]={}
    for b,sub in [("dev",T[T.exit<=dev_end]),("val",T[T.exit>dev_end]),("pool",T)]:
        a,c=sub[sub[s]].pts.tolist(),sub[~sub[s]].pts.tolist()
        r=block_bootstrap_difference(a,c,3,3); R[s][b]=(len(a),len(c),np.mean(a),np.mean(c),r.point_estimate,r.p_value)
ad=holm([R[s]["pool"][5] for s in states])
for s,h in zip(states,ad):
    line=" | ".join(f"{b}: n={R[s][b][0]}/{R[s][b][1]} m1={R[s][b][2]:+.0f} m0={R[s][b][3]:+.0f} diff={R[s][b][4]:+.0f} p={R[s][b][5]:.3f}" for b in ("dev","val","pool"))
    ok=R[s]["dev"][4]*R[s]["val"][4]>0 and R[s]["dev"][5]<.1 and R[s]["val"][5]<.1 and h<.1
    print(f"{s:9s} {line} holm={h:.3f}"+("  <-- PASSES" if ok else ""))
