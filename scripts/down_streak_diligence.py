"""Diligence on 'N consecutive down RTH days -> next-session long 10:00->close' (broad-screen candidate, 3 down days; family caveat: 1 of 84 Holm-tested cells, but DEV and VAL both individually significant at +50pt). Trusted data only.
Reports: N=2..5 sweep (DEV/VAL/2026), by year for N=3, overlap with NDC2 and D2N days, MAE/MFE, stop/trail with the gap-aware simulator, economics."""
import sys,pickle; sys.path.insert(0,'.'); sys.path.insert(0,'scripts')
import numpy as np, pandas as pd
from engine.features.significance import block_bootstrap_mean
from intraday_exit_study_lib import sim
D=pickle.load(open('reports/_intraday_cache/rth_days.pkl','rb')); ds=sorted(D)
c=pd.Series({d:D[d].close.iloc[-1] for d in ds}); h=pd.Series({d:D[d].high.max() for d in ds}); l=pd.Series({d:D[d].low.min() for d in ds}); rng=h-l; atr=rng.rolling(20).mean()
dn=(c<c.shift(1)); nx={ds[i]:ds[i+1] for i in range(len(ds)-1)}
def streak(n): 
    m=dn.copy()
    for k in range(1,n): m=m&dn.shift(k,fill_value=False)
    return m
def trades(m):
    out=[]
    for d in c.index[m.fillna(False)]:
        if d not in nx: continue
        g=D[nx[d]]; e=g.close.iloc[29]; out.append(dict(d=pd.Timestamp(nx[d]),sig=d,pnl=g.close.iloc[-1]-e-1.5,e=e,hi=g.high.values[30:],lo=g.low.values[30:],cl=g.close.values[30:]))
    return pd.DataFrame(out)
def s(x):
    if len(x)<8: return 'n=%3d too few'%len(x)
    r=block_bootstrap_mean(x.values,block_size=3,n_bootstrap=1500,seed=0); return 'n=%3d %+6.1f w%.2f p%.3f'%(len(x),x.mean(),(x>0).mean(),r.p_value)
for N in (2,3,4,5):
    X=trades(streak(N)); y=X.d.dt.year; print('N=%d DEV %s | VAL %s | 2026 %s | trades/yr %.1f'%(N,s(X.pnl[y<=2022]),s(X.pnl[(y>=2023)&(y<=2025)]),s(X.pnl[y==2026]),len(X)/7.4))
X=trades(streak(3)); X['y']=X.d.dt.year; print('N=3 by year:',X.groupby('y').pnl.agg(['count','mean']).round(1).T.to_dict('list'))
nd=set(pd.Timestamp(nx[d]) for d in c.index[((c<c.shift(1))&(rng>=1.2*atr)).fillna(False)] if d in nx); d2=set(pd.to_datetime(pd.read_csv('reports/mbo_d2n_trade_log_full_2020_2026.csv').entry_date))
ov_n=X.d.isin(nd); ov_d=X.d.isin(d2); print('overlap N=3 with NDC2: %d/%d ; with D2N: %d/%d ; non-overlap with both: n=%d mean %+.1f'%(ov_n.sum(),len(X),ov_d.sum(),len(X),(~ov_n&~ov_d).sum(),X.pnl[~ov_n&~ov_d].mean()))
mae=np.array([-(p.lo.min()-p.e) for p in X.itertuples()]); mfe=np.array([p.hi.max()-p.e for p in X.itertuples()]); print('MFE/MAE %.3f median MAE %.0f p90 MAE %.0f worst trade %.0f'%(mfe.mean()/mae.mean(),np.median(mae),np.quantile(mae,.9),X.pnl.min()))
paths=[dict(entry=p.e,hi=p.hi,lo=p.lo,cl=p.cl,t=np.array(['%03d'%i for i in range(len(p.cl))])) for p in X.itertuples()]
b=np.array([sim(p,1)-1.5 for p in paths]); print('baseline total %.0f'%b.sum())
for S in (100,150,200,300): x=np.array([sim(p,1,stop=S)-1.5 for p in paths]); print('stop %d total %.0f'%(S,x.sum()))
eq=np.cumsum(b); print('econ: $/yr/contract %.0f max DD $%.0f, monthly profitable %.0f%%'%(b.sum()*2/7.4,(eq-np.maximum.accumulate(eq)).min()*2,100*(X.assign(p=b).groupby(X.d.dt.to_period('M')).p.sum()>0).mean()))
X[['d','pnl']].assign(net_usd=X.pnl*2).to_csv('reports/down3_trade_log_2020_2026.csv',index=False)
