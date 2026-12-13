"""Opening-scalp study by gap state (2026-09-27, trusted data only). State at the open: OUT_UP (open > prior RTH high), OUT_DN (open < prior low), IN (inside prior range). Signal at 09:35 close: sign of the first-5-minute move (09:30 open -> 09:34 close).
Trade: enter 09:35 close (bar idx 4 close), exit 15 bars later (09:50), net 1.5pt; both continuation and fade reported. PRE-REGISTERED primary: continuation in OUT_UP, OUT_DN, IN (3 tests) + fade in the same 3, Holm(6) on pooled 2020-25. DEV 2020-22 / VAL 2023-25 / 2026."""
import sys,pickle; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from engine.features.significance import block_bootstrap_mean
from scripts.hs_daytrading_family import holm
D=pickle.load(open('reports/_intraday_cache/rth_days.pkl','rb')); ds=sorted(D); rows=[]
for i in range(1,len(ds)):
    g=D[ds[i]]; p=D[ds[i-1]]; o=g.open.iloc[0]; ph,pl=p.high.max(),p.low.min(); st='OUT_UP' if o>ph else ('OUT_DN' if o<pl else 'IN')
    mv=g.close.iloc[4]-o; 
    if mv==0: continue
    rows.append(dict(d=pd.Timestamp(ds[i]),st=st,sgn=np.sign(mv),g=g.close.iloc[19]-g.close.iloc[4]))
R=pd.DataFrame(rows); R['y']=R.d.dt.year
def s(x):
    if len(x)<10: return 'n=%3d too few'%len(x)
    r=block_bootstrap_mean(x.values,block_size=3,n_bootstrap=1500,seed=0); return 'n=%3d %+6.1f w%.2f p%.3f'%(len(x),x.mean(),(x>0).mean(),r.p_value)
ps=[]
for side,lab in ((1,'CONT'),(-1,'FADE')):
    for st in ('OUT_UP','OUT_DN','IN'):
        z=R[R.st==st]; x=side*z.sgn*z.g-1.5; a=x[z.y<=2022]; b=x[(z.y>=2023)&(z.y<=2025)]; c=x[z.y==2026]; pool=x[z.y<=2025]
        p=block_bootstrap_mean(pool.values,block_size=3,n_bootstrap=1500,seed=0).p_value; ps.append(p)
        print('%-4s %-6s DEV %s | VAL %s | 2026 %s | pooled p=%.3f'%(lab,st,s(a),s(b),s(c),p))
print('Holm(6):',np.round(holm(ps),3))
