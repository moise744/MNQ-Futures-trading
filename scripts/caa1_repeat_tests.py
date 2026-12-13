"""CAA1 template, repeated tests (2026-09-27; trusted data only): the registered rule takes only the FIRST heavy-volume test of the prior-day high/low per side per day. Here tests #1, #2, #3 (same day, same side, each still a heavy-volume test within 10% of prior-day range
without breaking) are evaluated separately, continuation direction, 15-bar hold, net 1.5pt, UNFILTERED by overnight range, engine thresholds unmodified. Pre-registered: 3 tests (#1 reference, #2, #3), Holm on pooled p for #2/#3. DEV/VAL/2026."""
import sys,pickle; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from engine.features.significance import block_bootstrap_mean
from engine.live_signals import mnq_caa1_causal_vol_threshold, MNQ_TOLERANCE_FRACTION
D=pickle.load(open('reports/_intraday_cache/rth_days.pkl','rb')); ds=sorted(D); fr=[]
for i,d in enumerate(ds):
    g=D[d].copy(); g['trade_date']=d
    if i>=1: g['phi']=D[ds[i-1]].high.max(); g['plo']=D[ds[i-1]].low.min()
    fr.append(g)
R=pd.concat(fr); R['vol_ratio']=R.volume/R.volume.rolling(20*390,min_periods=390).mean().shift(1); vt=mnq_caa1_causal_vol_threshold(R['vol_ratio']).to_numpy()
H,L,C,V,DT=R.high.to_numpy(),R.low.to_numpy(),R.close.to_numpy(),R.vol_ratio.to_numpy(),R.trade_date.to_numpy(); phi,plo=R.phi.to_numpy(),R.plo.to_numpy(); tol=(phi-plo)*MNQ_TOLERANCE_FRACTION
cnt={};out=[]
for i in range(len(R)):
    if np.isnan(phi[i]) or np.isnan(V[i]) or np.isnan(vt[i]) or V[i]<vt[i]: continue
    for side,cond in ((1,(phi[i]-tol[i])<=H[i]<phi[i]),(-1,plo[i]<L[i]<=(plo[i]+tol[i]))):
        if cond:
            k=(DT[i],side); cnt[k]=cnt.get(k,0)+1
            if i+15<len(R) and DT[i+15]==DT[i]: out.append((pd.Timestamp(DT[i]),cnt[k],side*(C[i+15]-C[i])-1.5))
E=pd.DataFrame(out,columns=['d','nth','pnl']); E['y']=E.d.dt.year
def s(x):
    if len(x)<10: return 'n=%3d too few'%len(x)
    r=block_bootstrap_mean(x.values,block_size=3,n_bootstrap=1500,seed=0); return 'n=%4d %+6.2f w%.2f p%.3f'%(len(x),x.mean(),(x>0).mean(),r.p_value)
for n in (1,2,3):
    z=E[E.nth==n]; print('test #%d DEV %s | VAL %s | 2026 %s'%(n,s(z.pnl[z.y<=2022]),s(z.pnl[(z.y>=2023)&(z.y<=2025)]),s(z.pnl[z.y==2026])))
