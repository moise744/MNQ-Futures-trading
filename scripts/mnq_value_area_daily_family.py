"""New MNQ strategy discovery (v22.438): daily value-area family with H_S's own frozen exit machinery (2xATR stop, arm/trail 1.0xATR, hold 5,
MIN_GAP 5 between same-type raw signals). Pre-registered, all reported. S2 = H_S reproduction (sanity). NEW: S1 short after close>prior VAH;
S3 long on re-entry (prior close < its prior VAL, today close >= prior VAL); S4 short on re-entry from above.
Unsized per-contract points, cost 1.5pt round trip. Rule: net mean >0 both blocks (dev 2020-22/val 2023-25), each block-bootstrap p<0.10, Holm(3 new) pooled<0.10."""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END
from scripts.hs_daytrading_family import daily_profile_full
from scripts.hs_fundamental_continuous_partial import holm
COST=1.5
minute=load_continuous_front_month(start=SAMPLE_START,end=SAMPLE_END)
prof=build_corrected_ohlc_profile(minute); full=daily_profile_full(minute)
prof["vah"]=full.vah.to_numpy(); prof["poc"]=full.poc.to_numpy()
hi,lo,cl=prof.high.to_numpy(),prof.low.to_numpy(),prof.close.to_numpy(); val,vah=prof.val.to_numpy(),prof.vah.to_numpy()
dates=pd.to_datetime(prof.date_only).to_numpy(); n=len(prof)
tr=np.r_[hi[0]-lo[0],[max(hi[i]-lo[i],abs(hi[i]-cl[i-1]),abs(lo[i]-cl[i-1])) for i in range(1,n)]]
atr=np.full(n,np.nan); atr[13]=tr[:14].mean()
for i in range(14,n): atr[i]=(atr[i-1]*13+tr[i])/14
def sim(i0,side):
    ec=cl[i0]; a=atr[i0]; stop=ec-side*2*a; peak=ec; armed=False   # peak = best excursion price
    for off in range(1,6):
        i=i0+off
        if i>=n: return None
        if (side==1 and lo[i]<=stop) or (side==-1 and hi[i]>=stop): return side*(stop-ec),off
        peak=max(peak,hi[i]) if side==1 else min(peak,lo[i])
        if not armed and side*(peak-ec)>=a: armed=True
        if armed: stop=max(stop,ec,peak-a) if side==1 else min(stop,ec,peak+a)
    i=i0+5
    return (side*(cl[i]-ec),5) if i<n else None
def events(kind):
    out=[]; last=-99
    for i in range(141,n-6):   # same warm-up as H_S engine
        if kind=="S1": c=cl[i]>vah[i-1]; s=-1
        elif kind=="S2": c=cl[i]<val[i-1]; s=1
        elif kind=="S3": c=(cl[i-1]<val[i-2]) and (cl[i]>=val[i-1]) and (cl[i]<=vah[i-1]); s=1
        else: c=(cl[i-1]>vah[i-2]) and (cl[i]<=vah[i-1]) and (cl[i]>=val[i-1]); s=-1
        if c and i-last>=5:
            last=i
            r=sim(i,s)
            if r: out.append(dict(entry=pd.Timestamp(dates[i]),exit=pd.Timestamp(dates[i+r[1]]),pts=r[0]-COST,hold=r[1]))
    return pd.DataFrame(out)
dev_end=pd.Timestamp("2022-12-31"); res={}
for k in ["S1","S2","S3","S4"]:
    t=events(k); res[k]=t
    print(f"\n{k}: n={len(t)}")
    for b,s in [("dev",t[t.exit<=dev_end]),("val",t[t.exit>dev_end]),("pool",t)]:
        r=block_bootstrap_mean(s.pts.tolist(),3)
        print(f"  {b:4s} n={len(s):3d} mean={s.pts.mean():+7.1f}pt win={100*(s.pts>0).mean():4.1f}% p={r.p_value:.3f}")
    print("  by year:", {y:(round(g.pts.mean(),1),len(g)) for y,g in t.groupby(t.entry.dt.year)})
new=["S1","S3","S4"]; ps=[block_bootstrap_mean(res[k].pts.tolist(),3).p_value for k in new]; ad=holm(ps)
for k,a in zip(new,ad):
    d=res[k][res[k].exit<=dev_end].pts; v=res[k][res[k].exit>dev_end].pts
    pd_=block_bootstrap_mean(d.tolist(),3).p_value; pv=block_bootstrap_mean(v.tolist(),3).p_value
    ok=d.mean()>0 and v.mean()>0 and pd_<.1 and pv<.1 and a<.1
    print(k,"holm pooled",round(a,3),"PASSES" if ok else "fail")
# H_S correlation of monthly P&L for any new
hs=res["S2"]; 
for k in new:
    a=res[k].set_index("exit").pts.resample("ME").sum(); b=hs.set_index("exit").pts.resample("ME").sum()
    j=pd.concat([a,b],axis=1).fillna(0); print(k,"monthly corr with H_S:",round(j.corr().iloc[0,1],2))
