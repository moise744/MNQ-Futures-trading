"""NDC2 mechanism on S&P 500 cash daily OHLC 1970-2026 (held-out instrument/eras). Proxy (declared before running): big-range down day = close<prior close AND (high-low) >= 1.2 x mean of the last 20 daily ranges (incl. the day);
target = NEXT day open->close return (gross %, proxy for 10:00->close). Baselines: all days, and big-range UP days. Eras 1970-89, 1990-2007, 2008-19 (fresh vs MNQ 2020-25 discovery) and 2020-26."""
import json,sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from engine.features.significance import block_bootstrap_mean
j=json.load(open(r'data\external_macro\sp500_raw_full_history.json'))['chart']['result'][0]; q=j['indicators']['quote'][0]
d=pd.DataFrame({'o':q['open'],'h':q['high'],'l':q['low'],'c':q['close']},index=pd.to_datetime(j['timestamp'],unit='s').normalize()); d=d[~d.index.duplicated()].dropna(); d=d[d.h>d.l]
d['rng']=d.h-d.l; d['atr']=d.rng.rolling(20).mean(); d['ret']=d.c/d.c.shift(1)-1; d['nx']=(d.c/d.o-1).shift(-1)*100
def s(x): 
    x=x.dropna()
    if len(x)<20: return 'n=%4d too few'%len(x)
    r=block_bootstrap_mean(x.values,block_size=5,n_bootstrap=2000,seed=0); return 'n=%4d mean %+.3f%% win %.2f p=%.3f'%(len(x),x.mean(),(x>0).mean(),r.p_value)
big=d.rng>=1.2*d.atr
for nm,lo,hi in (('1970-89',1970,1989),('1990-2007',1990,2007),('2008-19',2008,2019),('2020-26',2020,2026)):
    e=d[(d.index.year>=lo)&(d.index.year<=hi)]; b=big.reindex(e.index)
    print('%-9s ALL %s | BIGDOWN %s | BIGUP %s'%(nm,s(e.nx),s(e.nx[b&(e.ret<0)]),s(e.nx[b&(e.ret>0)])))
