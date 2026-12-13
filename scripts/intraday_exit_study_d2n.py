"""D2N exit-rule family study (owner-directed 2026-09-27: 'stop loss, trailing, let winners win more'). Entries frozen (unmodified rule); only the EXIT changes.
Blocks: DEV 2020-2022, VAL 2023-2026. Pre-registered adoption rule: beats baseline (hold to close, no stop) on total net points in BOTH blocks AND max drawdown not worse in
either block AND >=60% of its own family grid does the same (not a lone lucky cell). All cells reported. Cost 1.5pt per trade, 1 MNQ = $2/pt."""
import sys,pickle; sys.path.insert(0,'scripts'); sys.path.insert(0,'.')
import numpy as np, pandas as pd
from intraday_exit_study_lib import sim, stats
P=pickle.load(open('reports/_intraday_cache/d2n_paths.pkl','rb')); COST=1.5
dev=[p for p in P if p['date'].year<=2022]; val=[p for p in P if p['date'].year>=2023]
def run(**k): return [stats([sim(p,1,**k) for p in blk],COST,None) for blk in (dev,val)]
base=run(); print('n dev/val',len(dev),len(val))
def row(nm,r): 
    ok = all(r[i]['tot']>base[i]['tot'] and r[i]['dd']>=base[i]['dd'] for i in (0,1))
    print('%-34s DEV tot %8.0f dd %7.0f win %.2f | VAL tot %8.0f dd %7.0f win %.2f | %s'%(nm,r[0]['tot'],r[0]['dd'],r[0]['win'],r[1]['tot'],r[1]['dd'],r[1]['win'],'BEATS' if ok else '')); return ok
row('BASELINE hold-to-close',base); res={}
fam={'fixed stop':[dict(stop=s) for s in (75,100,150,200,300)],
 'immediate trail':[dict(trail=t) for t in (50,75,100,150,200,300)],
 'arm+trail':[dict(arm=a,trail=t) for a in (50,100,150,200) for t in (50,100,150)],
 'breakeven':[dict(be=a) for a in (50,100,150,200)],
 'be+stop300':[dict(be=a,stop=300) for a in (100,150,200)],
 'profit target':[dict(target=t) for t in (100,150,200,300,400)],
 'time exit':[dict(time_exit=t) for t in ('11:30','12:00','13:00','14:00','15:00','15:30')],
 'half off + rest close':[dict(half_target=t) for t in (100,150,200,300)],
 'half off + trail rest':[dict(half_target=t,arm=t,trail=150) for t in (100,150,200)]}
for f,cells in fam.items():
    print('---',f); oks=[row(str(c),run(**c)) for c in cells]; res[f]=np.mean(oks)
print('--- share of grid beating baseline (both blocks, dd not worse):',{k:round(v,2) for k,v in res.items()})
