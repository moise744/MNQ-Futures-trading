"""Monday-RTH: which pre-open, causal features predict the (unsized, per-contract) Monday P&L? Pre-registered 7 features,
rank correlation, block bootstrap, dev(2021-22)/val(2023-25) same sign p<0.10 both AND Holm(7) pooled <0.10 -> candidate."""
import sys; sys.path.insert(0,'.')
from datetime import date, time
import numpy as np, pandas as pd
from scipy.stats import rankdata
from engine.corpus import load_continuous_front_month
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date
minute=load_continuous_front_month(start=date(2020,1,1), end=date(2025,12,31))
m=build_corrected_trading_date(minute)
daily=m.groupby("trading_date").agg(open=("open","first"),high=("high","max"),low=("low","min"),close=("close","last")).sort_index()
rth=m[(m["ny_time"]>=time(9,30))&(m["ny_time"]<time(16,0))]
R=rth.groupby("trading_date").agg(o=("open","first"),h=("high","max"),l=("low","min"),c=("close","last"),n=("close","size")).sort_index()
R=R[R.n>=30]
idx=R.index; pos={d:i for i,d in enumerate(idx)}
rows=[]
for d in idx:
    if d.weekday()!=0: continue
    i=pos[d]
    if i<21: continue
    pc=R.c.iloc[i-1]; gap=(R.o.iloc[i]-pc)/pc
    fr=(R.c.iloc[i-1]-R.o.iloc[i-1])/R.o.iloc[i-1]
    clv=(R.c.iloc[i-1]-R.l.iloc[i-1])/max(R.h.iloc[i-1]-R.l.iloc[i-1],1e-9)
    w5=(R.c.iloc[i-1]/R.c.iloc[i-6]-1)
    sma=R.c.iloc[i-20:i].mean(); ext=(R.c.iloc[i-1]-sma)/sma
    vol=R.c.iloc[i-21:i].diff().std(ddof=1)
    rng_prev=(R.h.iloc[i-1]-R.l.iloc[i-1])/R.c.iloc[i-2]
    rows.append(dict(date=pd.Timestamp(d),pnl=R.c.iloc[i]-R.o.iloc[i],gap=gap,fri_ret=fr,fri_clv=clv,wk5=w5,ext20=ext,vol=vol,fri_rng=rng_prev))
T=pd.DataFrame(rows); T=T[T.date.dt.year>=2020].reset_index(drop=True)
feats=["gap","fri_ret","fri_clv","wk5","ext20","vol","fri_rng"]
rng=np.random.default_rng(3)
def rho(x,y): return np.corrcoef(rankdata(x),rankdata(y))[0,1]
def bp(x,y,B=3000,blk=3):
    n=len(x); obs=rho(x,y); st=np.arange(0,n-blk+1); nb=int(np.ceil(n/blk)); d=[]
    for _ in range(B):
        ix=np.concatenate([np.arange(s,s+blk) for s in rng.choice(st,nb)])[:n]; d.append(rho(x[ix],y[ix]))
    d=np.array(d); return obs,min(1,2*min((d<=0).mean(),(d>=0).mean()))
def holm(ps):
    ps=np.array(ps); o=np.argsort(ps); m_=len(ps); a=np.empty(m_); run=0
    for k,i in enumerate(o): run=max(run,(m_-k)*ps[i]); a[i]=min(1,run)
    return a
out=[]
for f in feats:
    r={}
    for b,sub in [("dev",T[(T.date.dt.year>=2020)&(T.date.dt.year<=2022)]),("val",T[T.date.dt.year>=2023]),("pool",T)]:
        r[b]=bp(sub[f].to_numpy(float),sub.pnl.to_numpy(float))
    out.append((f,r))
ad=holm([r["pool"][1] for f,r in out])
print(f"n Mondays={len(T)}  (dev 2020-22, val 2023-25)")
for (f,r),a in zip(out,ad):
    ok=(r["dev"][0]*r["val"][0]>0 and r["dev"][1]<.1 and r["val"][1]<.1 and a<.1)
    print(f"{f:8s} rho dev/val/pool {r['dev'][0]:+.2f}/{r['val'][0]:+.2f}/{r['pool'][0]:+.2f} p {r['dev'][1]:.3f}/{r['val'][1]:.3f}/{r['pool'][1]:.3f} holm {a:.3f}"+("  <-- PASSES" if ok else ""))
# tail: worst decile
cut=T.pnl.quantile(.10); w=T.pnl<=cut
print("worst-decile mean pct-rank of features (0.5=neutral):")
for f in feats: print(f"  {f:8s} {T[f].rank(pct=True)[w].mean():.2f}")
