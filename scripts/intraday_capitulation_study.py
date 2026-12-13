"""Intraday capitulation study (2026-09-27, trusted data only). PRE-REGISTERED primary: at checkpoints 10:30 / 11:30 / 13:00 ET (bar 60/120/210 closes), drop = (session open - price)/ATR (ATR = mean of prior 20 RTH ranges, causal);
LONG if drop >= 0.75, SHORT if rise >= 0.75 (first qualifying checkpoint event per day per checkpoint), exit 60 bars later (or last bar), net 1.5pt. Primary = 6 tests (3 checkpoints x 2 sides), Holm on pooled 2020-25.
Robustness (all reported): k in {0.5,0.75,1.0}, exit at RTH close. Blocks DEV 2020-22, VAL 2023-25, 2026 Jan-May (MBO-reconstructed)."""
import sys,pickle; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from engine.features.significance import block_bootstrap_mean
from scripts.hs_daytrading_family import holm
D=pickle.load(open('reports/_intraday_cache/rth_days.pkl','rb')); ds=sorted(D)
rg=pd.Series({d:D[d].high.max()-D[d].low.min() for d in ds}); atr=rg.rolling(20).mean().shift(1)
CP={'10:30':59,'11:30':119,'13:00':209}
def events(k,cp,side,hold):
    out=[]
    for d in ds:
        a=atr.get(d)
        if pd.isna(a): continue
        g=D[d]; c=g.close.values; o=g.open.values[0]; i=CP[cp]; mv=(o-c[i])/a if side>0 else (c[i]-o)/a
        if mv>=k:
            j=min(i+hold,len(c)-1) if hold else len(c)-1; out.append((d,side*(c[j]-c[i])-1.5))
    return pd.DataFrame(out,columns=['d','pnl'])
def s(x):
    if len(x)<10: return 'n=%3d too few'%len(x)
    r=block_bootstrap_mean(x.values,block_size=3,n_bootstrap=1500,seed=0); return 'n=%3d %+6.1f w%.2f p%.3f'%(len(x),x.mean(),(x>0).mean(),r.p_value)
def blk(e):
    y=e.d.map(lambda d:d.year); return e.pnl[y<=2022],e.pnl[(y>=2023)&(y<=2025)],e.pnl[y==2026],e.pnl[y<=2025]
ps=[]; print('PRIMARY k=.75 hold60')
for cp in CP:
    for side,nm in ((1,'LONG '),(-1,'SHORT')):
        a,b,c,pool=blk(events(0.75,cp,side,60)); p=block_bootstrap_mean(pool.values,block_size=3,n_bootstrap=1500,seed=0).p_value if len(pool)>=10 else 1.0; ps.append(p)
        print('%s %s DEV %s | VAL %s | 2026 %s | pooled p=%.3f'%(cp,nm,s(a),s(b),s(c),p))
print('Holm(6):',np.round(holm(ps),3))
print('ROBUSTNESS grid (DEV | VAL)')
for cp in CP:
    for side,nm in ((1,'LONG '),(-1,'SHORT')):
        for k in (0.5,0.75,1.0):
            for hold in (60,0):
                a,b,c,pool=blk(events(k,cp,side,hold)); print('%s %s k=%.2f %s: %s | %s'%(cp,nm,k,'hold60' if hold else 'toclose',s(a),s(b)))
