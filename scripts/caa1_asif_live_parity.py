"""As-if-live replay of CAA1 (filtered) over 2020-2025 via the engine's causal functions vs the research trade log: same entry timestamps/directions?"""
import sys; sys.path.insert(0,'.'); sys.path.insert(0,'scripts')
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from engine.live_signals import find_absorption_tests_causal, mnq_caa1_causal_orange_threshold, mnq_caa1_causal_vol_threshold
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_range_rth_volatility_evidence_gathering import build_daily_overnight_range
full=load_continuous_front_month(roll_adjust=True); rth=to_rth(full); rth['trade_date']=rth.index.date
hi=rth.groupby('trade_date').high.max(); lo=rth.groupby('trade_date').low.min(); ds=sorted(hi.index)
ph={ds[i]:hi[ds[i-1]] for i in range(1,len(ds))}; pl={ds[i]:lo[ds[i-1]] for i in range(1,len(ds))}
rth['prior_day_high']=rth.trade_date.map(ph); rth['prior_day_low']=rth.trade_date.map(pl)
rth['vol_ratio']=rth.volume/rth.volume.rolling(20*390,min_periods=390).mean().shift(1)
ev=find_absorption_tests_causal(rth,mnq_caa1_causal_vol_threshold(rth['vol_ratio']))
o=build_daily_overnight_range(full,rth); o['a']=o.overnight_range.shift(1).rolling(20).mean(); dr=o.overnight_range/o.a
ot=mnq_caa1_causal_orange_threshold(dr); ev['t']=pd.to_datetime(ev.trade_date); ev['r']=ev.t.map(dr); ev['c']=ev.t.map(ot)
ev=ev[(ev.test_dir!=0)&ev.r.notna()&ev.c.notna()&(ev.r<=ev.c)]
print('engine events:',len(ev))
log=pd.read_csv('reports/mnq_caa1_filtered_trade_log_2020_2025.csv'); print(list(log.columns),len(log))
a=set(pd.to_datetime(ev.index,utc=True)); b=set(pd.to_datetime(log.entry_ts,utc=True))
print('timestamp sets equal:',a==b,'| only-engine',len(a-b),'only-log',len(b-a))
d=dict(zip(pd.to_datetime(ev.index,utc=True),ev.test_dir)); dl=dict(zip(pd.to_datetime(log.entry_ts,utc=True),log.direction))
print('direction mismatches:',sum(1 for k in a&b if (d[k]>0)!=(dl[k]=='LONG')))
