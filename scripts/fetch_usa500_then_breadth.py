"""Fetch the Dukascopy S&P 500 CFD 2012-2019 first (for the pre-registered NQES1 era test, v23.113), then resume the breadth panel
chain. One fetcher at a time (Dukascopy throttles per IP). Resumable: existing day files are skipped."""
import datetime as dt, subprocess, sys
with open('reports/_fetch_USA500_2012_2019.log', 'a') as log:
    subprocess.run([sys.executable, 'scripts/fetch_dukascopy_index_1m.py', 'USA500IDXUSD', '2012-01-01', '2019-12-31'], stdout=log, stderr=subprocess.STDOUT)
with open('reports/_fetch_breadth_chain.log', 'a') as f:
    f.write(f'USA500 2012-2019 done {dt.datetime.now():%Y-%m-%d %H:%M}\n')
subprocess.run([sys.executable, 'scripts/fetch_breadth_panel_chain.py'])
