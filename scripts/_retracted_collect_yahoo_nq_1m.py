"""Append-only collector of free forward 1-minute NQ=F bars (Yahoo chart API, last ~7 days per call; run at least every few days so no gap opens).
Store: data/yahoo_nq_1m/nq_1m_all.csv (columns timestamp UTC, open, high, low, close, volume), de-duplicated by timestamp, never rewritten except by appending new rows.
Caveats (disclosed): NQ=F not MNQ (same index, volume differs), continuous contract NOT back-adjusted (roll seams: check gaps around quarterly expiries), Yahoo volume is delayed/approximate.
Feed it to the runner:  python scripts/paper_daily_run.py --bars-csv data/yahoo_nq_1m/nq_1m_all.csv  (needs history: concatenate with the corpus for warm-up, see paper_daily_run --help)."""
import requests, pandas as pd
from pathlib import Path
P=Path("data/yahoo_nq_1m/nq_1m_all.csv"); P.parent.mkdir(parents=True,exist_ok=True)
j=requests.get("https://query1.finance.yahoo.com/v8/finance/chart/NQ=F?range=7d&interval=1m",headers={"User-Agent":"Mozilla/5.0"},timeout=60).json()["chart"]["result"][0]
q=j["indicators"]["quote"][0]; n=pd.DataFrame({"open":q["open"],"high":q["high"],"low":q["low"],"close":q["close"],"volume":q["volume"]},index=pd.to_datetime(j["timestamp"],unit="s",utc=True)).dropna(); n.index.name="timestamp"
if P.exists():
    o=pd.read_csv(P,index_col=0,parse_dates=True); new=n[~n.index.isin(o.index)]; out=pd.concat([o,new]).sort_index()
else: new=n; out=n
out.to_csv(P); print("stored bars:",len(out),"| new this run:",len(new),"|",out.index[0],"->",out.index[-1])
