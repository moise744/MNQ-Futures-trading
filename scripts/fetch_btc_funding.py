"""Fetch Binance BTCUSDT perpetual funding-rate history 2019-09..2025-12-31 (2026 deliberately not fetched: S2 sealed). Free public API."""
import time, requests, pandas as pd
END = int(pd.Timestamp('2026-01-01', tz='UTC').timestamp() * 1000)
t, rows = int(pd.Timestamp('2019-09-01', tz='UTC').timestamp() * 1000), []
while t < END:
    r = requests.get('https://fapi.binance.com/fapi/v1/fundingRate', params={'symbol': 'BTCUSDT', 'startTime': t, 'limit': 1000}, timeout=30).json()
    if not r: break
    rows += [x for x in r if x['fundingTime'] < END]
    t = r[-1]['fundingTime'] + 1; time.sleep(0.3)
D = pd.DataFrame(rows); D['ts'] = pd.to_datetime(D.fundingTime, unit='ms', utc=True); D['rate'] = D.fundingRate.astype(float)
D[['ts', 'rate']].to_csv('data/btc_funding/btcusdt_funding_2019_2025.csv', index=False)
print(len(D), D.ts.min(), D.ts.max())
