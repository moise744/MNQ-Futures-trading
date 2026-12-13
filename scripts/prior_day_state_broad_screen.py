"""Broad, Holm-controlled prior-day-state screen for next-session intraday trades (2026-09-27, trusted data only). ALL cells reported; multiple-testing accounted by Holm over every cell (14 states x 3 windows x 2 sides = 84).
States (known at prior RTH close / next open): ret<=-1.5%, ret<=-0.75%, ret>=+0.75%, ret>=+1.5%, 2 consecutive down days, 3 consecutive down days, 2 consecutive up days, close below 20d SMA by >1 ATR,
close above 20d SMA by >1 ATR, prior day inside day, prior day outside day, opening gap (next open vs prior close) <= -0.5%, >= +0.5%, big-range down (NDC2 reference).
Windows (net 1.5pt): W1 09:35->close, W2 10:00->close, W3 13:00->close. Reported flag 'CAND' = same sign DEV & VAL, both block p<.10, Holm-adjusted pooled p<.10."""
import sys,pickle; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from engine.features.significance import block_bootstrap_mean
from scripts.hs_daytrading_family import holm
D=pickle.load(open('reports/_intraday_cache/rth_days.pkl','rb')); ds=sorted(D)
T=pd.DataFrame({'o':[D[d].open.iloc[0] for d in ds],'c':[D[d].close.iloc[-1] for d in ds],'h':[D[d].high.max() for d in ds],'l':[D[d].low.min() for d in ds]},index=ds)
T['rng']=T.h-T.l; T['atr']=T.rng.rolling(20).mean(); T['ret']=T.c/T.c.shift(1)-1; sma=T.c.rolling(20).mean(); dn=(T.ret<0); up=(T.ret>0)
gap=(T.o/T.c.shift(1)-1).shift(-1)     # next open vs this close (known at next open)
S={'ret<=-1.5%':T.ret<=-.015,'ret<=-0.75%':T.ret<=-.0075,'ret>=+0.75%':T.ret>=.0075,'ret>=+1.5%':T.ret>=.015,'2 down days':dn&dn.shift(1,fill_value=False),'3 down days':dn&dn.shift(1,fill_value=False)&dn.shift(2,fill_value=False),
   '2 up days':up&up.shift(1,fill_value=False),'below SMA20 >1ATR':(sma-T.c)>T.atr,'above SMA20 >1ATR':(T.c-sma)>T.atr,'inside day':(T.h<T.h.shift(1))&(T.l>T.l.shift(1)),'outside day':(T.h>T.h.shift(1))&(T.l<T.l.shift(1)),
   'gap<=-0.5%':gap<=-.005,'gap>=+0.5%':gap>=.005,'bigrange DOWN':dn&(T.rng>=1.2*T.atr)}
nx={ds[i]:ds[i+1] for i in range(len(ds)-1)}; W={'W1 0935-close':(4,None),'W2 1000-close':(29,None),'W3 1300-close':(209,None)}
cells=[]
for k,m in S.items():
    days=[d for d in T.index[m.fillna(False)] if d in nx]
    for wn,(i0,_) in W.items():
        g=pd.Series({nx[d]:D[nx[d]].close.iloc[-1]-D[nx[d]].close.iloc[i0] for d in days}); y=np.array([d.year for d in g.index])
        for side,lab in ((1,'L'),(-1,'S')):
            x=side*g-1.5; pool=x[y<=2025]
            if len(pool)<30: continue
            a=x[y<=2022]; b=x[(y>=2023)&(y<=2025)]; c=x[y==2026]
            if len(a)<10 or len(b)<10: continue
            pa=block_bootstrap_mean(a.values,block_size=3,n_bootstrap=800,seed=0).p_value; pb=block_bootstrap_mean(b.values,block_size=3,n_bootstrap=800,seed=0).p_value; pp=block_bootstrap_mean(pool.values,block_size=3,n_bootstrap=800,seed=0).p_value
            cells.append(dict(state=k,win=wn,side=lab,nD=len(a),mD=a.mean(),pD=pa,nV=len(b),mV=b.mean(),pV=pb,n26=len(c),m26=c.mean() if len(c) else np.nan,pp=pp))
C=pd.DataFrame(cells); C['holm']=holm(C.pp.values); C['cand']=((np.sign(C.mD)==np.sign(C.mV))&(C.pD<.10)&(C.pV<.10)&(C.holm<.10))
pd.set_option('display.width',250); print('cells tested:',len(C)); print(C.sort_values('pp').head(14).round(3).to_string()); print('CANDIDATES:'); print(C[C.cand].round(3).to_string())
