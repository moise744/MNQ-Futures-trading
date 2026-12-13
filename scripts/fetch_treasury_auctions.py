"""Fetch TreasuryDirect Note/Bond auction results 2011-2025 -> data/treasury_auctions/coupon_auctions_2011_2025.csv."""
import json, time, urllib.request
import pandas as pd
rows = []
for typ in ('Note', 'Bond'):
    for y in range(2011, 2026):
        url = f'https://www.treasurydirect.gov/TA_WS/securities/search?format=json&type={typ}&startDate={y}-01-01&endDate={y}-12-31'
        for k in range(4):
            try: js = json.loads(urllib.request.urlopen(url, timeout=60).read()); break
            except Exception as e: print('retry', typ, y, e); time.sleep(5 * (k + 1))
        rows += js; print(typ, y, len(js), flush=True); time.sleep(.5)
keep = ['cusip', 'securityType', 'securityTerm', 'auctionDate', 'reopening', 'tips', 'floatingRate', 'closingTimeCompetitive',
        'bidToCoverRatio', 'indirectBidderAccepted', 'competitiveAccepted', 'highYield']
df = pd.DataFrame(rows)[keep].drop_duplicates(['cusip', 'auctionDate'])
df.to_csv('data/treasury_auctions/coupon_auctions_2011_2025.csv', index=False); print(len(df))
