"""Fetch RRP (NY Fed), TGA (fiscaldata DTS) and WALCL (FRED) 2019-07..2025-12 -> data/fed_liquidity/*.csv"""
import json, os, urllib.request
import pandas as pd
os.makedirs('data/fed_liquidity', exist_ok=True)
H = {'User-Agent': 'Mozilla/5.0 research'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=120).read().decode()
# RRP, in yearly chunks
rows = []
for y in range(2019, 2026):
    js = json.loads(get(f'https://markets.newyorkfed.org/api/rp/reverserepo/propositions/search.json?startDate={y}-01-01&endDate={y}-12-31'))
    for o in js['repo']['operations']:
        rows.append(dict(date=o['operationDate'], rrp=o.get('totalAmtAccepted', 0)))
r = pd.DataFrame(rows).groupby('date').rrp.sum().reset_index()      # sum if >1 operation a day
r.to_csv('data/fed_liquidity/rrp.csv', index=False); print('RRP', len(r), r.date.min(), r.date.max())
# TGA
u = ('https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/operating_cash_balance'
     '?filter=record_date:gte:2019-07-01,record_date:lte:2025-12-31&page[size]=10000&fields=record_date,account_type,close_today_bal,open_today_bal')
js = json.loads(get(u)); T = pd.DataFrame(js['data']); T.to_csv('data/fed_liquidity/tga_raw.csv', index=False)
print('TGA raw', len(T), T.account_type.value_counts().head(8).to_dict())
# WALCL
open('data/fed_liquidity/walcl.csv', 'w').write(get('https://fred.stlouisfed.org/graph/fredgraph.csv?id=WALCL&cosd=2019-01-01&coed=2025-12-31'))
print('WALCL ok')
