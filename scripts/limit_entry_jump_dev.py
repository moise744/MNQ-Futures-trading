"""Limit-order execution for the NQ idiosyncratic-jump continuation (v22.518), DEV ONLY (< 2022-10-01; validation untouched).
Signals as frozen P1 (|z_1min|>3, non-overlapping, 09:45-15:30). Execution variants (pre-registered here):
 MKT : entry at close t (the frozen assumption), exit close t+5, cost 1.5 pt.
 LIM0: limit at close t, live during minute t+1 only; filled only if price trades THROUGH it by >=1 tick
       (long: low[t+1] <= limit-0.25; short: high[t+1] >= limit+0.25); exit close t+6 at market;
       cost 0.85 pt commission+fees + 0.25 pt exit slippage = 1.10 pt.
 LIM1: same, limit one tick better (long close t - 0.25).
 LIMB: limit 0.5*|jump| back into the jump (a pullback entry), live minutes t+1..t+2, exit 5 min after fill.
Unfilled signals are reported (missed trades). Fill-through rule = conservative adverse-selection model at 1-min resolution."""
import glob, pickle, numpy as np, pandas as pd
from scipy import stats
rows=[]
for f in sorted(glob.glob('data/dukascopy_index/USA500IDXUSD/*.pkl')):
    if f[-14:-4] < '2022-10-01': rows+=pickle.load(open(f,'rb'))
S=pd.DataFrame(rows,columns=['ts','o','h','l','c','v']).set_index('ts').sort_index(); S.index=pd.to_datetime(S.index,utc=True).tz_convert('America/New_York'); S=S[~S.index.duplicated()]; S=S[S.v>0].c
D=pickle.load(open('reports/_intraday_cache/rth_days.pkl','rb')); hist=[]; prev=None; R=[]
for d in sorted(D):
    if pd.Timestamp(d)>=pd.Timestamp('2022-10-01'): break
    g=D[d]
    if len(g)<380: continue
    x=g[['open','high','low','close']].join(S.rename('sp'),how='inner')
    if len(x)<360: continue
    c=x.close.to_numpy(); hi=x.high.to_numpy(); lo=x.low.to_numpy(); ln=np.log(c); ls=np.log(x.sp.to_numpy()); idx=x.index
    ok=prev is None or abs(c[0]/prev-1)<=.015; prev=c[-1]
    if len(hist)>=5 and ok:
        HN=np.concatenate([h[0] for h in hist[-5:]]);HS=np.concatenate([h[1] for h in hist[-5:]]); b=np.polyfit(HS,HN,1)[0]; sd=(HN-b*HS).std(); free=-1
        for i in range(1,len(c)-9):
            if i<=free: continue
            t=idx[i].time()
            if t<pd.Timestamp('09:45').time() or t>pd.Timestamp('15:30').time() or (idx[i+9]-idx[i-1]).seconds!=600: continue
            z=((ln[i]-ln[i-1])-b*(ls[i]-ls[i-1]))/sd
            if abs(z)<=3: continue
            s=np.sign(z); free=i+5; r=dict(day=pd.Timestamp(d), MKT=s*(c[i+5]-c[i])-1.5)
            for name,L in [('LIM0',c[i]),('LIM1',c[i]-s*.25)]:
                filled = lo[i+1]<=L-.25 if s>0 else hi[i+1]>=L+.25
                r[name]=s*(c[i+6]-L)-1.10 if filled else np.nan
            L=c[i]-s*.5*abs(c[i]-c[i-1]); r['LIMB']=np.nan
            for j in (i+1,i+2):
                if (lo[j]<=L-.25 if s>0 else hi[j]>=L+.25): r['LIMB']=s*(c[j+5]-L)-1.10; break
            R.append(r)
    hist.append((np.diff(ln),np.diff(ls)))
T=pd.DataFrame(R)
for k in ['MKT','LIM0','LIM1','LIMB']:
    x=T[k].dropna(); print(f'{k:5s} filled {len(x)}/{len(T)} ({len(x)/len(T):.0%})  net={x.mean():+.2f}  win={(x>0).mean():.2f}  p={stats.ttest_1samp(x,0).pvalue:.3f}  by yr '+' '.join(f'{y}:{v:+.2f}' for y,v in T.dropna(subset=[k]).groupby(T.day.dt.year)[k].mean().items()))
