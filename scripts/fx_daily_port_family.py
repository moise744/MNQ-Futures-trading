"""[FX port, v22.451] MNQ-derived daily mechanisms on EUR/USD, GBP/USD, USD/JPY (FX project corpus, bid-primary + real spread), daily bars cut at 17:00 New York.
Pre-registered per pair: F1 3-day-return z (vs trailing 60d) top/bottom decile -> fade, hold 3d; F2 close-location-value <=0.2 -> long / >=0.8 -> short, hold 1d;
F3 close below trailing-10d low -> long hold 5d. Net = signed bp - (spread at entry + spread at exit)/mid. dev 2015-2020 / val 2021-2025 (FX program's own split), Holm(3 rules x 3 pairs)."""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
import importlib.util
_sp=importlib.util.spec_from_file_location('fxcorpus','C:/Users/USER/Desktop/FX-Majors-trading/engine/corpus.py'); _m=importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m); load_range=_m.load_range
from engine.features.significance import block_bootstrap_mean
def holm(ps):
    ps=np.asarray(ps);o=np.argsort(ps);m=len(ps);a=np.empty(m);run=0
    for k,i in enumerate(o): run=max(run,(m-k)*ps[i]);a[i]=min(1,run)
    return a
def daily(sym):
    m=load_range(sym,"2015-01-01","2025-12-31"); m=m[m.volume>0] if False else m
    ny=m.index.tz_convert("America/New_York"); m=m.copy(); m.index=ny
    day=(m.index+pd.Timedelta(hours=7)).date   # 17:00 ET rollover
    g=m.groupby(day)
    d=pd.DataFrame({"o":g.open.first(),"h":g.high.max(),"l":g.low.min(),"c":g.close.last(),"s":g.spread.last()}); d.index=pd.to_datetime(d.index)
    return d[d.index.dayofweek<5].dropna()
res=[]; rows=[]
for sym in ["EURUSD","GBPUSD","USDJPY"]:
    d=daily(sym); c=d.c; r3=np.log(c).diff(3); z=r3/r3.rolling(60).std().shift(1)
    lo10=d.l.rolling(10).min().shift(1); clv=(d.c-d.l)/(d.h-d.l).replace(0,np.nan)
    def trade(mask,side,hold):
        out=[];last=-99
        idx=np.where(mask.fillna(False).to_numpy())[0]
        for i in idx:
            if i-last<hold or i+hold>=len(d): continue
            last=i; s=side.iloc[i] if hasattr(side,"iloc") else side
            g=s*(c.iloc[i+hold]/c.iloc[i]-1)*1e4; cost=(d.s.iloc[i]+d.s.iloc[i+hold])/c.iloc[i]*1e4
            out.append((d.index[i],g-cost,g))
        return pd.DataFrame(out,columns=["dt","net","gross"]).set_index("dt")
    T={"F1":trade((z>=z.rolling(500,min_periods=100).quantile(.9).shift(1))|(z<=z.rolling(500,min_periods=100).quantile(.1).shift(1)),-np.sign(z),3),
       "F2":trade((clv<=.2)|(clv>=.8),np.where(clv<=.2,1,-1) if False else pd.Series(np.where(clv<=.2,1,-1),index=d.index),1),
       "F3":trade(d.c<lo10,1,5)}
    for k,t in T.items():
        a=t[t.index<="2020-12-31"].net.values;b=t[t.index>"2020-12-31"].net.values
        pa=block_bootstrap_mean(a,3).p_value if len(a)>8 else 1;pb=block_bootstrap_mean(b,3).p_value if len(b)>8 else 1
        rows.append((sym,k,len(t),t.net.mean(),t.gross.mean(),a.mean(),pa,b.mean(),pb)); res.append(min(pa,pb)*2)
print("pair rule n netbp grossbp | dev net p | val net p")
for r in rows: print("%s %s n%d net %.1f gross %.1f | dev %.1f p%.3f | val %.1f p%.3f"%r)
