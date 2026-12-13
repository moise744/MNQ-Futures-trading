"""Fetch Dukascopy 1-minute BID candles for an index CFD (default USA500IDXUSD, the S&P 500 CFD), [start] [end] (default 2020-01-01..2026-05-31),
resumable (one .pkl per day under data/dukascopy_index/<SYMBOL>/), polite (3 threads, retries with backoff).
Source: Dukascopy Bank free public feed (same source as the project's XAU/USD corpus). Broker CFD quotes, not the
exchange tape; timestamps UTC. Scale: price = raw / 1000 (verified: USA500 2024-03-05 09:30 ET open 5109.5)."""
import sys, os, time, pickle, datetime as dt, threading
from concurrent.futures import ThreadPoolExecutor
import requests
sys.path.insert(0, 'xauusd-dukascopy-downloader')
from config import Config
from dukascopy import build_candle_url, decode_candle_file
SYM = sys.argv[1] if len(sys.argv) > 1 else 'USA500IDXUSD'
OUT = f'data/dukascopy_index/{SYM}'; os.makedirs(OUT, exist_ok=True)
UA = Config().user_agent; tl = threading.local()
def sess():
    if not hasattr(tl, 's'): tl.s = requests.Session(); tl.s.headers.update({'User-Agent': UA})
    return tl.s
def job(day):
    f = f'{OUT}/{day}.pkl'
    if os.path.exists(f): return 'skip'
    for k in range(8):
        try:
            r = sess().get(build_candle_url(SYM, day, 'bid'), timeout=60)
            if r.status_code == 200:
                rows = decode_candle_file(r.content, day, 1000) if r.content else []
                pickle.dump([(c.timestamp, c.open, c.high, c.low, c.close, c.volume) for c in rows], open(f, 'wb')); time.sleep(1.0); return 'ok'
            if r.status_code == 404: pickle.dump([], open(f, 'wb')); return '404'
        except Exception: pass
        time.sleep(min(300, 15 * 2 ** k))   # 503 throttling: back off hard
    return 'fail'
START = dt.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else dt.date(2020, 1, 1)
END = dt.date.fromisoformat(sys.argv[3]) if len(sys.argv) > 3 else dt.date(2026, 5, 31)
days = [START + dt.timedelta(d) for d in range((END - START).days + 1)]
days = [d for d in days if d.weekday() != 5]
if SYM.endswith('USUSD'): days = [d for d in days if d.weekday() != 6]   # single-stock CFDs have no Sunday session
with ThreadPoolExecutor(1) as ex:
    for i, res in enumerate(ex.map(job, days)):
        if i % 25 == 0: print(i, len(days), res, flush=True)
print('done', flush=True)
