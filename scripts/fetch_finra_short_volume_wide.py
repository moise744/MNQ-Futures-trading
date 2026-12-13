"""Fetch FINRA CNMS daily short-volume files for selected symbols. usage: python fetch_finra_short_volume.py START END
Output (append, resumable): data/finra_short_volume/cnms_selected.csv (Date, Symbol, ShortVolume, ShortExemptVolume, TotalVolume)."""
import os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
SYMS = {'QQQ', 'AAPL', 'MSFT', 'NVDA', 'AMZN', 'GOOGL', 'META', 'AVGO', 'TSLA', 'COST', 'NFLX', 'ADBE', 'PEP', 'CSCO', 'AMD', 'INTC', 'QCOM', 'TXN', 'AMGN', 'INTU', 'HON', 'AMAT', 'SBUX', 'ISRG', 'GILD', 'MU'}
OUT_DIR = 'data/finra_short_volume'; OUT = f'{OUT_DIR}/cnms_wide.csv'; DONE = f'{OUT_DIR}/done_dates_wide.txt'
os.makedirs(OUT_DIR, exist_ok=True)
start, end = pd.Timestamp(sys.argv[1]), pd.Timestamp(sys.argv[2])
done = set(open(DONE).read().split()) if os.path.exists(DONE) else set()
days = [d.strftime('%Y%m%d') for d in pd.bdate_range(start, end) if d.strftime('%Y%m%d') not in done]
def get(ds):
    for k in range(4):
        try:
            txt = urllib.request.urlopen(urllib.request.Request(f'https://cdn.finra.org/equity/regsho/daily/CNMSshvol{ds}.txt', headers={'User-Agent': 'Mozilla/5.0 research'}), timeout=60).read().decode()
            return ds, [l for l in txt.splitlines() if l.split('|')[1:2] and l.split('|')[1] in SYMS]
        except urllib.error.HTTPError as e:
            if e.code == 404: return ds, None          # holiday / no file
            time.sleep(3 * (k + 1))
        except Exception: time.sleep(3 * (k + 1))
    return ds, 'fail'
with ThreadPoolExecutor(4) as ex:
    for i, (ds, rows) in enumerate(ex.map(get, days)):
        if rows == 'fail': continue
        if rows:
            with open(OUT, 'a') as f:
                f.write('\n'.join(rows) + '\n')
        open(DONE, 'a').write(ds + '\n')
        if i % 100 == 0: print(i, len(days), ds, flush=True)
print('done', flush=True)
