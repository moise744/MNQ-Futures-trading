"""Cache of every RTH session (09:30-15:59 ET, >=380 bars) as OHLCV arrays, 2020-2025 (per-year loads of the Databento corpus, roll-adjusted) + 2026 Jan-May (MBO-reconstructed; volume = buy+sell). reports/_intraday_cache/rth_days.pkl"""
import sys,pickle; sys.path.insert(0,'.')
from datetime import date
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from scripts.hs_daytrading_family import rth_days
D={}
for y in range(2020,2026):
    for k,g in rth_days(load_continuous_front_month(start=date(y,1,1),end=date(y,12,31))).items(): D[k]=g[['open','high','low','close','volume']].copy()
m=pd.read_parquet('reports/_mbo_cache/flow_2026_true_ohlc.parquet'); ts=pd.to_datetime(m['minute'],utc=True).dt.tz_convert('America/New_York')
m=m.assign(ts=ts,volume=m.buy_vol+m.sell_vol).set_index('ts').sort_index(); m=m[(m.index.time>=pd.Timestamp('09:30').time())&(m.index.time<=pd.Timestamp('15:59').time())]
for k,g in m.groupby(m.index.date):
    if len(g)>=380: D[k]=g[['open','high','low','close','volume']].copy()
pickle.dump(D,open('reports/_intraday_cache/rth_days.pkl','wb')); print(len(D),'sessions',min(D),max(D))
