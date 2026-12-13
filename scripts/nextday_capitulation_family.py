"""Next-session intraday long family after 'capitulation-type' down days (2026-09-27), motivated by D2N's large-range finding; goal: more trades than D2N's ~27/yr.
Pre-registered (all use RTH-session daily bars, causal 20d mean RTH range as ATR; all: long at the 10:00 ET bar close of the NEXT session, exit that session's last RTH close, net 1.5pt):
 C1 prior-day RTH return <= -1.5%;  C2 prior-day return < 0 AND range >= 1.2 ATR;  C3 prior-day close is a 5-day closing low AND CLV>1/3;  C4 prior-day return < 0 AND close in top 2/3 of its range (CLV>1/3) AND range >= 1.0 ATR.
Blocks DEV 2020-22 / VAL 2023-25 / OOS 2026 Jan-May (MBO-reconstructed). Benchmark: all next sessions. Holm over the 4 rules on pooled 2020-25 block-bootstrap p."""
import sys; sys.path.insert(0,'.')
from datetime import date
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.hs_daytrading_family import rth_days, holm
D={}
for y in range(2020,2026): D.update(rth_days(load_continuous_front_month(start=date(y,1,1),end=date(y,12,31))))
m=pd.read_parquet('reports/_mbo_cache/flow_2026_true_ohlc.parquet'); ts=pd.to_datetime(m['minute'],utc=True).dt.tz_convert('America/New_York')
m=m.assign(ts=ts).set_index('ts').sort_index(); m=m[(m.index.time>=pd.Timestamp('09:30').time())&(m.index.time<=pd.Timestamp('15:59').time())]
for d,g in m.groupby(m.index.date):
    if len(g)>=380: D[d]=g[['open','high','low','close']]
ds=sorted(D); rows=[]
for i,d in enumerate(ds):
    g=D[d]; rows.append(dict(d=d,o=g.open.iloc[0],h=g.high.max(),l=g.low.min(),c=g.close.iloc[-1],e=g.close.iloc[29],x=g.close.iloc[-1]))
T=pd.DataFrame(rows).set_index('d'); T['rng']=T.h-T.l; T['atr']=T.rng.rolling(20).mean().shift(0)  # includes the day itself (RTH range known at its close)
T['ret']=T.c/T.c.shift(1)-1; T['clv']=(T.c-T.l)/T.rng; T['low5']=T.c<=T.c.rolling(5).min()
T['pnl_next']=(T.x-T.e).shift(-1)-1.5; T['nd']=pd.Series(T.index,index=T.index).shift(-1)
rules={'C1':T.ret<=-0.015,'C2':(T.ret<0)&(T.rng>=1.2*T.atr),'C3':T.low5&(T.clv>1/3),'C4':(T.ret<0)&(T.clv>1/3)&(T.rng>=1.0*T.atr)}
def s(x):
    if len(x)<8: return 'n=%3d too few'%len(x)
    r=block_bootstrap_mean(x.values,block_size=3,n_bootstrap=2000,seed=0); return 'n=%3d mean %+6.1f win %.2f p=%.3f'%(len(x),x.mean(),(x>0).mean(),r.p_value)
base=T.pnl_next.dropna(); print('ALL next sessions: DEV %s | VAL %s'%(s(base[[d.year<=2022 for d in base.index]]),s(base[[2023<=d.year<=2025 for d in base.index]])))
ps=[]
for k,v in rules.items():
    x=T.loc[v.fillna(False),'pnl_next'].dropna(); dv=x[[d.year<=2022 for d in x.index]]; va=x[[2023<=d.year<=2025 for d in x.index]]; oo=x[[d.year==2026 for d in x.index]]
    pool=x[[d.year<=2025 for d in x.index]]; p=block_bootstrap_mean(pool.values,block_size=3,n_bootstrap=2000,seed=0).p_value; ps.append(p)
    print('%s DEV %s | VAL %s | OOS26 %s | pooled p=%.3f  trades/yr %.1f'%(k,s(dv),s(va),s(oo),p,len(pool)/6))
print('Holm(4) adjusted pooled p:',np.round(holm(ps),3))
