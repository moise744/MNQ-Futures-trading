"""Owner-free data route for the NQES1 era test (v23.113): once the breadth chain has finished AMAT (the 20th stock, enough for the
pre-registered >= 20-stock breadth test), stop the chain and fetch the Dukascopy S&P 500 CFD (USA500IDXUSD) 2012-01-01..2019-12-31,
then restart the chain to finish the remaining stocks. Dukascopy throttles per IP, so only one fetcher runs at a time."""
import datetime as dt, os, subprocess, sys, time

LOG = 'reports/_fetch_breadth_chain.log'
while 'AMAT done 2026' not in open(LOG).read():
    time.sleep(120)
ps = "Get-CimInstance Win32_Process -Filter \"Name like 'python%'\" | ForEach-Object { \"$($_.ProcessId)|$($_.CommandLine)\" }"
for line in subprocess.run(['powershell', '-NoProfile', '-Command', ps], capture_output=True, text=True).stdout.splitlines():
    pid, _, cmd = line.partition('|')
    if 'fetch_breadth_panel_chain.py' in cmd or ('fetch_dukascopy_index_1m.py' in cmd and 'USUSD' in cmd):
        subprocess.run(['taskkill', '/F', '/PID', pid.strip()], capture_output=True)
with open('reports/_fetch_USA500_2012_2019.log', 'w') as log:
    subprocess.run([sys.executable, 'scripts/fetch_dukascopy_index_1m.py', 'USA500IDXUSD', '2012-01-01', '2019-12-31'],
                   stdout=log, stderr=subprocess.STDOUT)
with open(LOG, 'a') as f:
    f.write(f'USA500 2012-2019 done {dt.datetime.now():%Y-%m-%d %H:%M}; restarting chain\n')
subprocess.Popen([sys.executable, 'scripts/fetch_breadth_panel_chain.py'])
