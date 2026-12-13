"""Prior-completed-day state -> next-session FIRST-HOUR trade (2026-09-27, trusted data only). Trade: 09:35 close -> 10:30 close (bar idx 4 -> 59), net 1.5pt, LONG and SHORT reported for each state.
PRE-REGISTERED states (all known at prior close): S1 big-range down day (NDC2: ret<0 & range>=1.2 ATR); S2 prior close in bottom decile of its own range (CLV<=0.1); S3 prior close in top decile (CLV>=0.9);
S4 prior RTH volume >= 1.5 x its causal 20-day mean; S5 big-range UP day (ret>0 & range>=1.2 ATR). 10 tests (5 states x 2 sides), Holm on pooled 2020-25. DEV 2020-22 / VAL 2023-25 / 2026."""
import sys,pickle; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from engine.features.significance import block_bootstrap_mean
from scripts.hs_daytrading_family import holm
D=pickle.load(open('reports/_intraday_cache/rth_days.pkl','rb')); ds=sorted(D)
T=pd.DataFrame({'c':[D[d].close.iloc[-1] for d in ds],'h':[D[d].high.max() for d in ds],'l':[D[d].low.min() for d in ds],'v':[D[d].volume.sum() for d in ds]},index=ds)
T['rng']=T.h-T.l; T['atr']=T.rng.rolling(20).mean(); T['ret']=T.c/T.c.shift(1)-1; T['clv']=(T.c-T.l)/T.rng; T['vr']=T.v/T.v.rolling(20).mean()
S={'S1 bigrange DOWN':(T.ret<0)&(T.rng>=1.2*T.atr),'S2 close bottom decile':T.clv<=0.1,'S3 close top decile':T.clv>=0.9,'S4 volume spike':T.vr>=1.5,'S5 bigrange UP':(T.ret>0)&(T.rng>=1.2*T.atr)}
nx={ds[i]:ds[i+1] for i in range(len(ds)-1)}
def s(x):
    if len(x)<10: return 'n=%3d too few'%len(x)
    r=block_bootstrap_mean(x.values,block_size=3,n_bootstrap=1500,seed=0); return 'n=%3d %+6.1f w%.2f p%.3f'%(len(x),x.mean(),(x>0).mean(),r.p_value)
ps=[]
for k,m in S.items():
    days=[d for d in T.index[m.fillna(False)] if d in nx]; g=[(nx[d],D[nx[d]].close.iloc[59]-D[nx[d]].close.iloc[4]) for d in days]; e=pd.DataFrame(g,columns=['d','g']); y=e.d.map(lambda d:d.year)
    for side,lab in ((1,'LONG '),(-1,'SHORT')):
        x=side*e.g-1.5; a=x[y<=2022]; b=x[(y>=2023)&(y<=2025)]; c=x[y==2026]; pool=x[y<=2025]
        p=block_bootstrap_mean(pool.values,block_size=3,n_bootstrap=1500,seed=0).p_value; ps.append(p)
        print('%-24s %s DEV %s | VAL %s | 2026 %s | pooled p=%.3f'%(k,lab,s(a),s(b),s(c),p))
print('Holm(10):',np.round(holm(ps),3))
