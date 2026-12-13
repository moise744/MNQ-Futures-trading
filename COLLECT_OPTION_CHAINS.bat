@echo off
REM Free daily option-chain collector (OPT program). Scheduled by Windows Task Scheduler.
cd /d "C:\Users\USER\Desktop\MNQ-Futures-trading"
"C:\Users\USER\AppData\Local\Programs\Python\Python312\python.exe" scripts\options\collect_chains.py >> data\options_snapshots\collector_log.txt 2>&1
