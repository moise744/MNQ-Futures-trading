"""Diligence on P1 (high VRP long) and P3 (deep-contango short) leads (v22.447): threshold grids, random-day permutation, overlap with H_S/V3. Nothing tuned."""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from scripts._va_common import *
from scripts.hs_fundamental_broad_overlay import fred
d=pd.DatetimeIndex(dates); vix=fred("fred_vixcls.csv","VIXCLS").reindex(d).ffill(); vxv=fred("fred_vxvcls.csv","VXVCLS").reindex(d).ffill()
rv=pd.Series(cl,index=d).pct_change().rolling(20).std()*np.sqrt(252)*100
vrp=vix-rv; ratio=(vix/vxv).to_numpy()
def ev(mask,side):
    out=[]; last=-99
    for i in range(260,n-7):
        if mask[i] and i-last>=5:
            last=i; r=sim(i+1,side)
            if r: out.append((pd.Timestamp(dates[i+1]),pd.Timestamp(dates[i+1+r[1]]),r[0]-COST))
    return pd.DataFrame(out,columns=["entry","exit","pts"])
def line(t):
    dv=t[t.exit<="2022-12-31"].pts; vl=t[t.exit>"2022-12-31"].pts
    return f"n={len(t):3d} mean={t.pts.mean():+7.1f} win={100*(t.pts>0).mean():4.1f}% dev={dv.mean():+7.1f}({len(dv)}) val={vl.mean():+7.1f}({len(vl)}) yrs={ {y:round(g.pts.mean()) for y,g in t.groupby(t.entry.dt.year)} }"
print("P1 grid: VRP >= trailing-252d pct")
for q in (0.6,0.7,0.8,0.9):
    m=(vrp>=vrp.rolling(252).quantile(q).shift(1)).fillna(False).to_numpy(); print(f" q={q}",line(ev(m,1)))
print("P1 alt absolute VRP >= x:")
for x in (5,8,10,15): print(f" vrp>={x}",line(ev((vrp>=x).fillna(False).to_numpy(),1)))
print("P3 grid: VIX/VIX3M <= x (short)")
for x in (0.80,0.85,0.88,0.90): print(f" ratio<={x}",line(ev(ratio<=x,-1)))
allL=np.array([r[2] for i in range(260,n-7) if (r:=sim(i+1,1)) and False] or [0])
import numpy as np
L=np.array([sim(i+1,1)[0]-COST for i in range(260,n-8) if sim(i+1,1)]); S=np.array([sim(i+1,-1)[0]-COST for i in range(260,n-8) if sim(i+1,-1)])
print("\nall-days mean long",round(L.mean(),1),"short",round(S.mean(),1))
rng=np.random.default_rng(1)
for name,mask,side,base in [("P1",(vrp>=vrp.rolling(252).quantile(.8).shift(1)).fillna(False).to_numpy(),1,L),("P3",ratio<=0.85,-1,S)]:
    t=ev(mask,side); obs=t.pts.mean(); p=(np.array([rng.choice(base,len(t),replace=False).mean() for _ in range(20000)])>=obs).mean(); print(name,"permutation p vs random days:",p)
# overlap of P1/P3 windows with H_S hybrid
hs=pd.read_csv('reports/hs_calibrated_hybrid_trade_log_2021_2025.csv',parse_dates=['entry_date','exit_date'])
for name,mask,side in [("P1",(vrp>=vrp.rolling(252).quantile(.8).shift(1)).fillna(False).to_numpy(),1),("P3",ratio<=0.85,-1)]:
    t=ev(mask,side); o=[bool(((hs.entry_date<=r.exit)&(hs.exit_date>=r.entry)).any()) for r in t.itertuples()]
    a=t.set_index("exit").pts*2; b=hs.set_index("exit_date").gross_usd
    mm=pd.concat([a.groupby(a.index.to_period("M")).sum(),b.groupby(b.index.to_period("M")).sum()],axis=1).fillna(0)
    print(name,"overlap with H_S",sum(o),"/",len(t),"monthly corr",round(mm.corr().iloc[0,1],2))
