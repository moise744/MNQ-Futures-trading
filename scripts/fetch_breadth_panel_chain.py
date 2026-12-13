"""v23.12 breadth panel: fetch / resume every constituent sequentially (polite, resumable). 2020-2025 only (2026 S2 not fetched).
Replaces fetch_breadth_panel_chain.sh (its child shell could not find python). Existing day files are skipped by the fetcher."""
import datetime as dt, subprocess, sys

NAMES = ['AAPL', 'MSFT', 'NVDA', 'AMZN', 'GOOGL', 'AVGO', 'TSLA', 'COST', 'NFLX', 'AMD', 'ADBE', 'PEP', 'CSCO', 'INTC', 'QCOM',
         'TXN', 'AMGN', 'INTU', 'HON', 'AMAT', 'SBUX', 'ISRG', 'GILD', 'MU', 'ADP', 'MDLZ', 'PYPL', 'LRCX', 'CMCSA', 'TMUS', 'ORCL']
for s in NAMES:
    with open(f'reports/_fetch_{s}.log', 'w') as log:
        subprocess.run([sys.executable, 'scripts/fetch_dukascopy_index_1m.py', f'{s}USUSD', '2020-01-01', '2025-12-31'],
                       stdout=log, stderr=subprocess.STDOUT)
    with open('reports/_fetch_breadth_chain.log', 'a') as f:
        f.write(f'{s} done {dt.datetime.now():%Y-%m-%d %H:%M}\n')
