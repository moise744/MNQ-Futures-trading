@echo off
REM Double-click once a day after putting your MNQ 1-minute export in data\forward_bars\inbox\
cd /d "%~dp0"
REM Risk per trade: $25 = 5% of a $500 account. Change the number as the account grows (5% of the balance).
python scripts\forward_daily_all.py --risk-usd 25 --account 500 %*
echo.
pause
