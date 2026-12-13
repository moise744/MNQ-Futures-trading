"""Overnight-drift strategy family (v22.445) -- hold MNQ from RTH close (15:59 bar close) to next RTH open (09:30 bar open); the strategy itself was never tested
(v19.21 tested overnight return as a PREDICTOR of RTH). NOTE: holds overnight (H_S also does). Pre-registered 4, all reported, unsized per-contract pts, cost 1.5pt:
O1 every day; O2 only after an RTH down day (close<open); O3 only after 3-day cumulative RTH return <= -1%; O4 only when VIX/VIX3M >= 0.95 (prior close, published 16:15).
Rule: net mean>0 both blocks (dev 2020-22/val 2023-25), block-bootstrap p<.10 each, Holm(4)<.10 pooled."""
import sys; sys.path.insert(0,'.')
from datetime import date, time
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date
from scripts.hs_fundamental_continuous_partial import holm
from scripts.hs_fundamental_broad_overlay import fred
mi=load_continuous_front_month(start=date(2020,1,1),end=date(2025,12,31)); m=build_corrected_trading_date(mi)
rth=m[(m["ny_time"]>=time(9,30))&(m["ny_time"]<time(16,0))]
R=rth.groupby("trading_date").agg(o=("open","first"),c=("close","last"),n=("close","size")).sort_index(); R=R[R.n>=30]
R.index=pd.to_datetime(R.index)
on=(R.o.shift(-1)-R.c)-1.5                     # close d -> open next trading day
rr=(R.c-R.o); r3=R.c.pct_change(3)
vix=fred("fred_vixcls.csv","VIXCLS"); vxv=fred("fred_vxvcls.csv","VXVCLS"); ratio=(vix/vxv).reindex(R.index).ffill()
sets={"O1":pd.Series(True,index=R.index),"O2":rr<0,"O3":r3<=-0.01,"O4":ratio>=0.95}
dev_end=pd.Timestamp("2022-12-31"); res={}
for k,mk in sets.items():
    x=on[mk.fillna(False)].dropna(); res[k]=x
    print(f"\n{k}: n={len(x)} mean={x.mean():+.2f} win={100*(x>0).mean():.1f}% total={x.sum():.0f}")
    for b,s in [("dev",x[x.index<=dev_end]),("val",x[x.index>dev_end]),("pool",x)]:
        r=block_bootstrap_mean(s.tolist(),5); print(f"  {b:4s} n={len(s):4d} mean={s.mean():+6.2f} p={r.p_value:.3f}")
    print("  by year:",{y:round(g.mean(),1) for y,g in x.groupby(x.index.year)})
ad=holm([block_bootstrap_mean(res[k].tolist(),5).p_value for k in sets])
for k,a in zip(sets,ad):
    x=res[k]; d=x[x.index<=dev_end]; v=x[x.index>dev_end]
    ok=d.mean()>0 and v.mean()>0 and block_bootstrap_mean(d.tolist(),5).p_value<.1 and block_bootstrap_mean(v.tolist(),5).p_value<.1 and a<.1
    print(k,"holm",round(a,3),"PASSES" if ok else "fail")
