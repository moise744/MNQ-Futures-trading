"""[FX port, v22.452] Range-exhaustion follow/fade (MNQ v22.450 analogue, realized-vol proxy since no FX implied vol on disk). Window W = 00:00-08:00 ET (Tokyo+London).
ratio = range(W)/trailing-60d mean of range(W) (shifted). Pre-registered per pair (EURUSD,GBPUSD,USDJPY): X1 ratio>=trailing-252d 80th pct -> FADE W direction, enter 08:00 ET, exit 17:00 ET;
X2 same event FOLLOW; (no third). Net = bp - (spread at entry + spread at exit)/mid using the median spread of the +-5 min around each time. dev 2015-2020 / val 2021-2025. Holm over 6."""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd, importlib.util
from engine.features.significance import block_bootstrap_mean
_sp=importlib.util.spec_from_file_location('fxcorpus','C:/Users/USER/Desktop/FX-Majors-trading/engine/corpus.py'); _m=importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
def holm(ps):
    ps=np.asarray(ps);o=np.argsort(ps);m=len(ps);a=np.empty(m);run=0
    for k,i in enumerate(o): run=max(run,(m-k)*ps[i]);a[i]=min(1,run)
    return a
allp=[];rows=[]
for sym in ["EURUSD","GBPUSD","USDJPY"]:
    m=_m.load_range(sym,"2015-01-01","2025-12-31"); m.index=m.index.tz_convert("America/New_York")
    t=m.index.time; rows_=[]
    g=m.groupby(m.index.date)
    for d,x in g:
        w=x.between_time("00:00","07:59"); e=x.between_time("08:00","08:04"); f=x.between_time("16:57","17:00")
        if len(w)<400 or len(e)==0 or len(f)==0: continue
        rows_.append(dict(date=pd.Timestamp(d),rng=w.high.max()-w.low.min(),mv=w.close.iloc[-1]-w.open.iloc[0],entry=e.open.iloc[0],exit=f.close.iloc[-1],sp=e.spread.median()+f.spread.median()))
    D=pd.DataFrame(rows_).set_index("date"); D=D[D.index.dayofweek<5]
    D["ratio"]=D.rng/D.rng.rolling(60).mean().shift(1); q=D.ratio.rolling(252).quantile(.8).shift(1)
    E=D[D.ratio>=q].dropna(); dirn=np.sign(E.mv); gross=dirn*(E.exit-E.entry)/E.entry*1e4; cost=E.sp/E.entry*1e4
    for k,sg in (("X1 fade",-1),("X2 follow",1)):
        net=sg*gross-cost; a=net[net.index<="2020-12-31"].values;b=net[net.index>"2020-12-31"].values
        pa=block_bootstrap_mean(a,3).p_value;pb=block_bootstrap_mean(b,3).p_value; allp.append(max(pa,pb))
        print(sym,k,"n",len(net),"net %.2f gross %.2f cost %.2f | dev %.2f p%.3f | val %.2f p%.3f"%(net.mean(),(sg*gross).mean(),cost.mean(),a.mean(),pa,b.mean(),pb),net.groupby(net.index.year).mean().round(1).to_dict(),flush=True)
print("holm(max p per row)",holm(allp).round(3))
