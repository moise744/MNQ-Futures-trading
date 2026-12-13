"""Extract per-trade minute paths (bars after the 10:00 entry bar through RTH close) for every D2N trade in the full log, 2020-2026, so exit-rule families can be tested
on the frozen entries. Per-year loads for 2020-2025 (matches the log), MBO-reconstructed parquet for 2026. Saves reports/_intraday_cache/d2n_paths.pkl"""
import sys, pickle
from datetime import date
from pathlib import Path
sys.path.insert(0,'.')
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from scripts.hs_daytrading_family import rth_days
log=pd.read_csv('reports/mbo_d2n_trade_log_full_2020_2026.csv',parse_dates=['entry_date'])
out=[]
for y in range(2020,2026):
    days=rth_days(load_continuous_front_month(start=date(y,1,1),end=date(y,12,31)))
    for _,r in log[log.entry_date.dt.year==y].iterrows():
        g=days.get(r.entry_date.date())
        if g is None: continue
        e=float(g.close.iloc[29]); 
        assert abs(e-r.entry)<1e-6,(r.entry_date,e,r.entry)
        out.append(dict(date=r.entry_date,entry=e,hi=g.high.values[30:],lo=g.low.values[30:],cl=g.close.values[30:],t=np.array([x.strftime('%H:%M') for x in g.index[30:]])))
m=pd.read_parquet('reports/_mbo_cache/flow_2026_true_ohlc.parquet'); ts=pd.to_datetime(m['minute'],utc=True).dt.tz_convert('America/New_York')
m=m.assign(ts=ts).set_index('ts').sort_index(); m=m[(m.index.time>=pd.Timestamp('09:30').time())&(m.index.time<=pd.Timestamp('15:59').time())]
for _,r in log[log.entry_date.dt.year==2026].iterrows():
    g=m[m.index.date==r.entry_date.date()]
    e=float(g.close.iloc[29]); print('2026',r.entry_date.date(),len(g),round(e-r.entry,2))
    out.append(dict(date=r.entry_date,entry=e,hi=g.high.values[30:],lo=g.low.values[30:],cl=g.close.values[30:],t=np.array([x.strftime('%H:%M') for x in g.index[30:]])))
Path('reports/_intraday_cache').mkdir(exist_ok=True); pickle.dump(out,open('reports/_intraday_cache/d2n_paths.pkl','wb')); print(len(out),'trades saved of',len(log))
