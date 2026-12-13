"""Genuinely fresh (post-May-2026) forward look at NDC2 using Yahoo NQ=F 5-minute bars (last ~60 days, fetched directly from the chart API; NQ and MNQ track the same index).
Saves the raw pull to data/yahoo_nq_5m/nq_5m_<date>.csv (append-only snapshots). Signal per the frozen rule (engine.live_ndc2): prior RTH day closes below the previous RTH close AND RTH range >= 1.2 x mean of last 20 RTH ranges.
Entry = close of the 09:55 5m bar (=10:00 ET), exit = last RTH 5m close (15:55 bar), net 1.5pt. Roll guard: NQ=F is not back-adjusted, so any day whose RTH open gaps >1.0% from the prior close is skipped as a possible contract-roll seam (disclosed)."""
import sys, requests; sys.path.insert(0,'.')
from pathlib import Path
import numpy as np, pandas as pd
from engine.live_ndc2 import ndc2_signal
j=requests.get("https://query1.finance.yahoo.com/v8/finance/chart/NQ=F?range=60d&interval=5m",headers={"User-Agent":"Mozilla/5.0"},timeout=60).json()["chart"]["result"][0]
q=j["indicators"]["quote"][0]; d=pd.DataFrame({"open":q["open"],"high":q["high"],"low":q["low"],"close":q["close"],"volume":q["volume"]},index=pd.to_datetime(j["timestamp"],unit="s",utc=True)).dropna()
Path("data/yahoo_nq_5m").mkdir(parents=True,exist_ok=True); d.to_csv("data/yahoo_nq_5m/nq_5m_%s.csv"%pd.Timestamp.now().strftime("%Y%m%d"))
et=d.index.tz_convert("America/New_York"); m=(et.time>=pd.Timestamp("09:30").time())&(et.time<=pd.Timestamp("15:55").time())
r=d[m].copy(); r.index=et[m]; days={k:g for k,g in r.groupby(r.index.date) if len(g)>=70}
ds=sorted(days); cl=[days[k].close.iloc[-1] for k in ds]; rg=[days[k].high.max()-days[k].low.min() for k in ds]
print("RTH sessions:",len(ds),ds[0],"->",ds[-1])
rows=[]
for i in range(len(ds)-1):
    if not ndc2_signal(cl[:i+1],rg[:i+1]): continue
    nd=ds[i+1]; g=days[nd]; gap=g.open.iloc[0]/cl[i]-1
    e=g.close.iloc[5] if len(g)>5 else np.nan   # bar labelled 09:55 closes at 10:00
    rows.append(dict(signal_day=ds[i],next=nd,gap=round(gap*100,2),entry=e,exit=g.close.iloc[-1],pnl=g.close.iloc[-1]-e-1.5))
R=pd.DataFrame(rows); print(R.to_string() if len(R) else "no signals"); 
if len(R):
    ok=R[R.gap.abs()<=1.0]; print("roll-guarded n=%d mean %.1f win %.2f total %.0f pts (skipped %d)"%(len(ok),ok.pnl.mean(),(ok.pnl>0).mean(),ok.pnl.sum(),len(R)-len(ok)))
print("NOTE: pre-warm-up; first evaluable signal needs 20 prior RTH ranges.")
