"""Diligence on NDC2 = next-session long (10:00 ET bar close -> RTH close, net 1.5pt) after a down RTH day whose range >= 1.2 x causal 20-day mean RTH range (no VAL involved).
Family of 4 pre-registered at nextday_capitulation_family.py (Holm .000). Reports economics, MAE/MFE, stop test, monthly/yearly, CPCV, overlap with D2N."""
import sys; sys.path.insert(0,'.')
src=open('scripts/nextday_capitulation_family.py').read().split("rules={")[0]; exec(src)
import itertools
from scipy.stats import ttest_1samp
mask=((T.ret<0)&(T.rng>=1.2*T.atr)).fillna(False)
ev=T[mask].dropna(subset=['pnl_next']); rows=[]
for d,r in ev.iterrows():
    nd=r.nd; g=D[nd]; e=g.close.iloc[29]; hi=g.high.values[30:]-e; lo=g.low.values[30:]-e; cl=g.close.values[30:]-e
    rows.append(dict(nd=pd.Timestamp(nd),pnl=cl[-1]-1.5,mfe=hi.max(),mae=-lo.min(),lo=lo,cl=cl))
X=pd.DataFrame(rows); X['y']=X.nd.dt.year
print('n',len(X),'mean %.1f win %.2f median %.1f worst %.0f best %.0f  $/yr/contract %.0f'%(X.pnl.mean(),(X.pnl>0).mean(),X.pnl.median(),X.pnl.min(),X.pnl.max(),X.pnl.sum()*2/7.4))
print('MFE/MAE mean ratio %.3f | median MAE %.0f p90 MAE %.0f'%(X.mfe.mean()/X.mae.mean(),X.mae.median(),X.mae.quantile(.9)))
eq=X.pnl.cumsum(); print('trade-level max DD %.0f pts ($%.0f); longest losing streak %d'%((eq-eq.cummax()).min(),(eq-eq.cummax()).min()*2,max((len(list(g)) for k,g in itertools.groupby(X.pnl<0) if k),default=0)))
mo=X.groupby(X.nd.dt.to_period('M')).pnl.sum(); print('active months %d, profitable %.0f%%, worst month %.0f pts'%(len(mo),100*(mo>0).mean(),mo.min()))
for S in (100,150,200,300):
    r=[max(-S-1.5,p) if l.min()<=-S else p for p,l in zip(X.pnl,X.lo)]; print('stop %3d: total %.0f vs %.0f no-stop'%(S,sum(r),X.pnl.sum()))
n=6; idx=np.array_split(np.arange(len(X)),n); sg=0; sig=0; tot=0
for a,b in itertools.combinations(range(n),2):
    v=X.pnl.values[np.r_[idx[a],idx[b]]]; tot+=1; sg+=v.mean()>0; sig+=(v.mean()>0 and ttest_1samp(v,0).pvalue<.05)
print('CPCV 6 groups: %d/%d signed, %d/%d significant'%(sg,tot,sig,tot))
d2=set(pd.to_datetime(pd.read_csv('reports/mbo_d2n_trade_log_full_2020_2026.csv').entry_date).dt.date); ov=X.nd.dt.date.isin(d2)
print('overlap with D2N %d/%d; non-overlap n=%d mean %.1f'%(ov.sum(),len(X),(~ov).sum(),X.pnl[~ov].mean()))
sh=X[X.y<=2025]; print('trades/yr %.1f | excl 2025: mean %.1f'%(len(X)/7.4,X[X.y!=2025].pnl.mean()))
print('--- stop test with the gap-through-aware simulator (stop fills at worse of stop and previous close), and outlier sensitivity')
sys.path.insert(0,'scripts'); from intraday_exit_study_lib import sim
paths=[]
for d,r in ev.iterrows():
    g=D[r.nd]; paths.append(dict(entry=g.close.iloc[29],hi=g.high.values[30:],lo=g.low.values[30:],cl=g.close.values[30:],t=np.array(['%03d'%i for i in range(len(g.close.values[30:]))])))
base=np.array([sim(p,1)-1.5 for p in paths]); print('baseline total %.0f'%base.sum())
for S in (100,150,200,300): x=np.array([sim(p,1,stop=S)-1.5 for p in paths]); print('stop %3d total %.0f win %.2f dd %.0f'%(S,x.sum(),(x>0).mean(),(np.cumsum(x)-np.maximum.accumulate(np.cumsum(x))).min()))
for a,t in ((150,100),(200,150),(300,150)): x=np.array([sim(p,1,arm=a,trail=t)-1.5 for p in paths]); print('arm %d trail %d total %.0f'%(a,t,x.sum()))
w=np.clip(X.pnl.values,*np.percentile(X.pnl,[1,99])); print('winsorized 1/99 mean %.1f; drop top trade mean %.1f'%(w.mean(),np.sort(X.pnl.values)[:-1].mean()))
X[['nd','pnl']].assign(net_usd=X.pnl*2.0).to_csv('reports/ndc2_trade_log_2020_2026.csv',index=False); print('saved reports/ndc2_trade_log_2020_2026.csv')
