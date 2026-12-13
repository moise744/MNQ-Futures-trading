"""Fetch ICSA first prints from ALFRED vintages (one CSV per vintage date; first print = last observation of vintage V).
Output: data/prerelease/claims/claims_first_prints.csv (vintage_date, week_ending, first_print). Resumable."""
import os, re, time, urllib.request
import pandas as pd

OUT_DIR = 'data/prerelease/claims'
OUT = f'{OUT_DIR}/claims_first_prints.csv'
os.makedirs(OUT_DIR, exist_ok=True)
html = urllib.request.urlopen('https://alfred.stlouisfed.org/series/downloaddata?seid=ICSA', timeout=60).read().decode()
vint = sorted(set(re.findall(r'value="(20\d\d-\d\d-\d\d)"', html)))
vint = [v for v in vint if '2011-10-01' <= v <= '2025-12-31']
done = set(pd.read_csv(OUT).vintage_date) if os.path.exists(OUT) else set()
print(f'{len(vint)} vintages, {len(done)} already fetched', flush=True)
for i, v in enumerate(vint):
    if v in done: continue
    cosd = (pd.Timestamp(v) - pd.Timedelta(days=45)).date()
    url = f'https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=ICSA&vintage_date={v}&cosd={cosd}'
    for attempt in range(4):
        try:
            txt = urllib.request.urlopen(url, timeout=60).read().decode(); break
        except Exception as e:
            print('retry', v, e, flush=True); time.sleep(5 * (attempt + 1))
    else:
        continue
    rows = [r.split(',') for r in txt.strip().splitlines()[1:] if r.split(',')[1] not in ('', '.')]
    wk, val = rows[-1]
    pd.DataFrame([dict(vintage_date=v, week_ending=wk, first_print=int(float(val)))]).to_csv(
        OUT, mode='a', header=not os.path.exists(OUT), index=False)
    if i % 50 == 0: print(i, v, wk, val, flush=True)
print('done', flush=True)
