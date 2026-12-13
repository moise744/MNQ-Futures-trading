"""Intraday-only book view (owner prefers intraday): D2N, CAA1 (filtered), Monday-RTH (MEDIUM cost), 1 contract each, 2021-2025 monthly and daily P&L. All subsets, equal-risk
weights by inverse monthly std (rule fixed), plus scaled-contract dollar view and a joint block-bootstrap of months (3-mo blocks, 5,000 paths, 12-month horizon, with 30% mean haircut)."""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd, itertools
R='reports/'
def per(s,f): return s.groupby(s.index.to_period(f)).sum()
d2=pd.read_csv(R+'mbo_d2n_trade_log_full_2020_2026.csv'); d2=d2.assign(d=pd.to_datetime(d2.entry_date)).set_index('d').net_usd
ca=pd.read_csv(R+'mnq_caa1_filtered_trade_log_2020_2025.csv',parse_dates=['trade_date']).set_index('trade_date').net_pnl_usd
mo=pd.concat([pd.read_csv(R+'monday_rth_strategy_trade_log.csv'),pd.read_csv(R+'monday_rth_strategy_2025_holdout_trade_log.csv')]); mo=mo.assign(d=pd.to_datetime(mo.date)).set_index('d').net_pts_MEDIUM*2.0
nd=pd.read_csv(R+'ndc2_trade_log_2020_2026.csv',parse_dates=['nd']).set_index('nd').net_usd
S={'D2N':d2,'CAA1f':ca,'MonRTH':mo,'NDC2':nd}
idx=pd.period_range('2021-01','2025-12',freq='M'); M=pd.DataFrame({k:per(v,'M').reindex(idx).fillna(0.0) for k,v in S.items()})
D=pd.DataFrame({k:v.groupby(v.index.normalize()).sum() for k,v in S.items()}).fillna(0.0); D=D[(D.index>='2021-01-01')&(D.index<='2025-12-31')]
print('monthly corr:\n',M.corr().round(2).to_string()); print('daily corr:\n',D.corr().round(2).to_string())
print('trades/yr:',{k:round(v[(v.index>='2021-01-01')&(v.index<='2025-12-31')].shape[0]/5,1) for k,v in S.items()})
w=1/M.std(); w=w/w.sum()*len(w); print('equal-risk weights',w.round(2).to_dict())
def rep(cols,ww):
    p=(M[cols]*ww[cols]).sum(axis=1); eq=p.cumsum(); dd=(eq-eq.cummax()).min(); return p.sum(),p.mean()/p.std(),int((p<0).sum()),dd,p.min()
print('%-22s %8s %7s %6s %8s %8s'%('subset (weights)','total$','SRm','loseM','maxDD','worstM'))
for r in range(1,5):
    for cols in itertools.combinations(M.columns,r):
        cols=list(cols); t=rep(cols,w); print('%-22s %8.0f %7.2f %3d/60 %8.0f %8.0f'%('+'.join(cols),*t))
print('1-contract-each (unweighted) all four:'); p=M.sum(axis=1); print('  total $%.0f  $/yr %.0f  monthly mean %.0f sd %.0f  losing %d/60  worst month %.0f  maxDD %.0f'%(p.sum(),p.sum()/5,p.mean(),p.std(),(p<0).sum(),p.min(),(p.cumsum()-p.cumsum().cummax()).min()))
dd=D.sum(axis=1); print('  daily: worst day %.0f best %.0f, winning days %.1f%% of %d active days'%(dd.min(),dd.max(),100*(dd[dd!=0]>0).mean(),(dd!=0).sum()))
rng=np.random.default_rng(3); X=M.values.copy(); tot=X.sum(axis=1); 
for hc in (0,0.3):
    y=(X-hc*X.mean(axis=0)).sum(axis=1); out=[]
    for _ in range(5000):
        seq=[]
        while len(seq)<12: s=rng.integers(0,60); seq+=[y[(s+k)%60] for k in range(3)]
        out.append(seq[:12])
    o=np.array(out); eq=o.cumsum(axis=1); dm=(eq-np.maximum.accumulate(np.hstack([np.zeros((5000,1)),eq]),axis=1)[:,1:]).min(axis=1)
    print('bootstrap haircut %.0f%%: 12mo total p5/p50/p95 %.0f/%.0f/%.0f | P(loss yr) %.3f | maxDD p95/p99 %.0f/%.0f | losing months %.0f%%'%(100*hc,*np.percentile(o.sum(axis=1),[5,50,95]),(o.sum(axis=1)<0).mean(),*np.percentile(dm,[5,1]),100*(o<0).mean()))
