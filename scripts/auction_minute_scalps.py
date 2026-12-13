"""Auction-minute scalps (v22.519), pre-registered before any result. MNQ 24h 1-min bars (Databento 2020-25, MBO-reconstructed 2026).
 O1: R = close 09:30 - close 09:29 (cash opening auction minute); trade sign(R) close 09:31 -> close 09:35
 O2: same R; close 09:31 -> close 09:40
 C1: R = close 16:00 - close 15:59 (cash closing auction minute); trade sign(R) close 16:01 -> close 16:14
One test each on the signed gross (the fade is the mirror). Cost 1.5. DEV 2020-22 / VAL 2023-25 / 2026.
Survival: same sign, |gross| > cost, p<.05 NET in both blocks (net tested against 0). Holm over 3 on pooled net p."""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from scipy import stats
from scripts.wsgta_method_backtest import load
d=load(); M=pd.concat([d['old'],d['new']]); M=M[~M.index.duplicated()].sort_index(); C=M.close
def p(day,hm):
    v=C.get(pd.Timestamp(f'{day} {hm}',tz='America/New_York')); return float(v) if v is not None else np.nan
rows=[]
for day in sorted(set(M.index.date)):
    if pd.Timestamp(day).weekday()>4: continue
    for name,(a,b,e0,e1) in {'O1 open-minute ->09:35':('09:29','09:30','09:31','09:35'),'O2 open-minute ->09:40':('09:29','09:30','09:31','09:40'),'C1 close-minute ->16:14':('15:59','16:00','16:01','16:14')}.items():
        x=[p(day,t) for t in (a,b,e0,e1)]
        if np.all(np.isfinite(x)) and x[1]!=x[0] and abs(x[1]/x[0]-1)<.01: rows.append(dict(test=name,day=pd.Timestamp(day),g=np.sign(x[1]-x[0])*(x[3]-x[2])))
T=pd.DataFrame(rows); T['blk']=T.day.dt.year.map(lambda y:'DEV' if y<=2022 else ('VAL' if y<=2025 else 'F26'))
out=[]
for n,g in T.groupby('test'):
    side=np.sign(g[g.blk!='F26'].g.mean()); r={'test':n,'side':'cont' if side>0 else 'fade'}
    for b in ['DEV','VAL','F26']:
        x=side*g[g.blk==b].g-1.5; r[f'{b}_n']=len(x); r[f'{b}_gross']=(side*g[g.blk==b].g).mean(); r[f'{b}_net']=x.mean(); r[f'{b}_pnet']=stats.ttest_1samp(x,0).pvalue if len(x)>2 else np.nan
    r['pool_pnet']=stats.ttest_1samp(side*g[g.blk!='F26'].g-1.5,0).pvalue
    r['SURVIVES']=bool(r['DEV_net']>0 and r['VAL_net']>0 and r['DEV_pnet']<.05 and r['VAL_pnet']<.05); out.append(r)
O=pd.DataFrame(out); pd.set_option('display.width',250); pd.set_option('display.max_columns',30); print(O.round(3).to_string(index=False))
