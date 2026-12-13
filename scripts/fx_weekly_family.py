"""[FX, v22.452] Weekly-horizon FX: daily bars cut 17:00 ET cached to reports/_fx_daily_cache.pkl (median-of-day spread as cost basis, x2 round trip).
Pre-registered (Holm over 3 rules x 3 pairs = 9, both-blocks p<0.10): W1 time-series momentum: sign of 20d return -> hold 5d; W2 USD-composite reversal: composite=mean(EUR,GBP,-JPY 5d log ret) top/bottom decile
(trailing 500d) -> trade each pair against the composite move, hold 5d; W3 same composite FOLLOW hold 20d. Non-overlapping (MIN_GAP=hold). dev 2015-2020, val 2021-2025."""
import sys,os; sys.path.insert(0,'.')
import numpy as np, pandas as pd, importlib.util
from engine.features.significance import block_bootstrap_mean
CACHE="reports/_fx_daily_cache.pkl"
if os.path.exists(CACHE): D=pd.read_pickle(CACHE)
else:
    _sp=importlib.util.spec_from_file_location('fxcorpus','C:/Users/USER/Desktop/FX-Majors-trading/engine/corpus.py'); _m=importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m); D={}
    for s in ["EURUSD","GBPUSD","USDJPY"]:
        m=_m.load_range(s,"2015-01-01","2025-12-31"); m.index=m.index.tz_convert("America/New_York"); day=(m.index+pd.Timedelta(hours=7)).date; g=m.groupby(day)
        d=pd.DataFrame({"c":g.close.last(),"h":g.high.max(),"l":g.low.min(),"s":g.spread.median()}); d.index=pd.to_datetime(d.index); D[s]=d[d.index.dayofweek<5]
    pd.to_pickle(D,CACHE)
def holm(ps):
    ps=np.asarray(ps);o=np.argsort(ps);m=len(ps);a=np.empty(m);run=0
    for k,i in enumerate(o): run=max(run,(m-k)*ps[i]);a[i]=min(1,run)
    return a
C=pd.DataFrame({k:v.c for k,v in D.items()}).dropna(); S=pd.DataFrame({k:v.s for k,v in D.items()}).reindex(C.index).ffill()
L=np.log(C); comp5=(L.EURUSD.diff(5)+L.GBPUSD.diff(5)-L.USDJPY.diff(5))/3
hi=comp5.rolling(500,min_periods=100).quantile(.9).shift(1); lo=comp5.rolling(500,min_periods=100).quantile(.1).shift(1)
out={}
def run(name,pair,sig,hold):
    r=[];last=-99
    for i in np.where(sig.ne(0).to_numpy())[0]:
        if i-last<hold or i+hold>=len(C): continue
        last=i; sd=sig.iloc[i]; g=sd*(C[pair].iloc[i+hold]/C[pair].iloc[i]-1)*1e4; cost=2*S[pair].iloc[i]/C[pair].iloc[i]*1e4
        r.append((C.index[i],g-cost,g))
    out[(name,pair)]=pd.DataFrame(r,columns=["dt","net","gross"]).set_index("dt")
for p in C.columns:
    run("W1",p,np.sign(L[p].diff(20)).fillna(0),5)
    sgn=np.where(comp5>=hi,1,np.where(comp5<=lo,-1,0)); sgn=pd.Series(sgn,index=C.index)*(-1 if p!="USDJPY" else 1)  # composite up = USD down; trade pair vs composite move
    run("W2",p,-sgn if False else sgn.where(sgn!=0,0),5)
    sg2=pd.Series(np.where(comp5>=hi,1,np.where(comp5<=lo,-1,0)),index=C.index)*(1 if p!="USDJPY" else -1)
    run("W3",p,sg2,20)
ps=[];print("rule pair n net gross | dev p | val p")
for k,t in out.items():
    a=t[t.index<="2020-12-31"].net.values;b=t[t.index>"2020-12-31"].net.values
    pa=block_bootstrap_mean(a,3).p_value if len(a)>8 else 1;pb=block_bootstrap_mean(b,3).p_value if len(b)>8 else 1; ps.append(max(pa,pb))
    print(k,len(t),"net %.1f gross %.1f | dev %.1f p%.3f | val %.1f p%.3f"%(t.net.mean(),t.gross.mean(),a.mean(),pa,b.mean(),pb),flush=True)
print("holm",holm(ps).round(2))
