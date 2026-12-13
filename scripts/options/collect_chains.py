"""Daily free option-chain collector (OPT program): saves Cboe delayed-quote chains + VIX/VXN/VIX1D/VIX9D files into
data/options_snapshots/<YYYY-MM-DD_HHMM>/. Builds a REAL-price history so the OPT strategies can later be tested on actual quotes
(no historical chains are owned; no purchases). Run after the US close (e.g. 22:30 Kigali), and optionally at 09:35 NY (15:35 Kigali).
Uses a generic client name only (never the owner's email)."""
import datetime as dt, os, sys, urllib.request

UA = {'User-Agent': 'Mozilla/5.0 (options-research)'}
CHAINS = ['QQQ', 'SPY', '_XSP', '_NANOS', '_SPX']
IDX = ['VIX', 'VXN', 'VIX1D', 'VIX9D']


def get(url, path):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r, open(path, 'wb') as f: f.write(r.read())
        return os.path.getsize(path)
    except Exception as e:
        print('FAILED', url, e); return 0


stamp = dt.datetime.now().strftime('%Y-%m-%d_%H%M'); out = os.path.join('data', 'options_snapshots', stamp); os.makedirs(out, exist_ok=True)
for s in CHAINS: print(s, get(f'https://cdn-api.cboe.com/api/global/delayed_quotes/options/{s}.json', os.path.join(out, f'{s}.json')))
for s in IDX: print(s, get(f'https://cdn.cboe.com/api/global/us_indices/daily_prices/{s}_History.csv', os.path.join(out, f'{s}_History.csv')))
print('saved', out)
