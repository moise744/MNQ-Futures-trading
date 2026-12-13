"""Heavy-volume absorption-test template (CAA1's construction, engine causal functions, UNMODIFIED rules) applied to NEW objective levels (2026-09-27; trusted data only). PRE-REGISTERED family of 3 (no other levels tried):
 F1 prior-day Value Area High/Low (70% volume profile, 5pt buckets of RTH typical price);  F2 prior-TWO-day combined high/low;  F3 prior-calendar-week high/low.
Event = first heavy-volume (causal 40-day top-tercile) test of the level from the inside within 10% of the pair width without breaking; direction continuation (resistance test -> LONG, support test -> SHORT); entry event-bar close, exit 15 bars later (same day), net 1.5pt.
Both directions ALSO reported as fade (mirror). Blocks DEV 2020-22 / VAL 2023-25 / 2026 Jan-May. Holm over 3 pooled tests."""
import sys,pickle; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from engine.features.significance import block_bootstrap_mean
from engine.live_signals import find_absorption_tests_causal, mnq_caa1_causal_vol_threshold
from scripts.hs_daytrading_family import holm
D=pickle.load(open('reports/_intraday_cache/rth_days.pkl','rb')); ds=sorted(D)
def va(g):
    tp=((g.high+g.low+g.close)/3).values; v=g.volume.values; b=np.round(tp/5)*5; prof=pd.Series(v).groupby(b).sum().sort_index(); poc=prof.idxmax(); tot=prof.sum(); acc=prof[poc]; lo=hi=poc; idx=list(prof.index); i=idx.index(poc); l,h=i,i
    while acc<0.7*tot and (l>0 or h<len(idx)-1):
        up=prof.iloc[h+1] if h<len(idx)-1 else -1; dn=prof.iloc[l-1] if l>0 else -1
        if up>=dn: h+=1; acc+=up
        else: l-=1; acc+=dn
    return idx[h],idx[l]
H={d:D[d].high.max() for d in ds}; L={d:D[d].low.min() for d in ds}; VA={d:va(D[d]) for d in ds}
wk={d:pd.Timestamp(d).isocalendar()[:2] for d in ds}
frames=[]
for i,d in enumerate(ds):
    g=D[d].copy(); g['trade_date']=d
    if i>=1: g['f1h'],g['f1l']=VA[ds[i-1]]
    if i>=2: g['f2h']=max(H[ds[i-1]],H[ds[i-2]]); g['f2l']=min(L[ds[i-1]],L[ds[i-2]])
    pw=[x for x in ds[:i] if wk[x]!=wk[d] and (wk[x][0],wk[x][1])<wk[d]]
    if pw:
        lastw=wk[pw[-1]]; members=[x for x in pw if wk[x]==lastw]; g['f3h']=max(H[x] for x in members); g['f3l']=min(L[x] for x in members)
    frames.append(g)
R=pd.concat(frames); vol_avg=R.volume.rolling(20*390,min_periods=390).mean().shift(1); R['vol_ratio']=R.volume/vol_avg
vt=mnq_caa1_causal_vol_threshold(R['vol_ratio']); pos={ts:i for i,ts in enumerate(R.index)}; C=R.close.values; DT=R.trade_date.values
def run(f):
    X=R.copy(); X['prior_day_high']=X[f+'h']; X['prior_day_low']=X[f+'l']; ev=find_absorption_tests_causal(X,vt); ev=ev[ev.test_dir!=0]; out=[]
    for ts,r in ev.iterrows():
        i=pos[ts]
        if i+15>=len(R) or DT[i+15]!=DT[i]: continue
        out.append((pd.Timestamp(r.trade_date),r.test_dir*(C[i+15]-C[i])))
    return pd.DataFrame(out,columns=['d','g'])
def s(x):
    if len(x)<10: return 'n=%3d too few'%len(x)
    r=block_bootstrap_mean(x.values,block_size=3,n_bootstrap=1500,seed=0); return 'n=%4d %+6.2f w%.2f p%.3f'%(len(x),x.mean(),(x>0).mean(),r.p_value)
ps=[]
for f,nm in (('f1','VAH/VAL'),('f2','2-day H/L'),('f3','prior-week H/L')):
    e=run(f); y=e.d.dt.year
    for side,lab in ((1,'CONTINUATION'),(-1,'FADE')):
        x=(side*e.g-1.5); a=x[y<=2022]; b=x[(y>=2023)&(y<=2025)]; c=x[y==2026]; pool=x[y<=2025]
        p=block_bootstrap_mean(pool.values,block_size=3,n_bootstrap=1500,seed=0).p_value if len(pool)>=10 else 1
        if side==1: ps.append(p)
        print('%-15s %-12s DEV %s | VAL %s | 2026 %s | pooled p=%.3f'%(nm,lab,s(a),s(b),s(c),p))
print('Holm(3) continuation:',np.round(holm(ps),3))
