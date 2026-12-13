@echo off
REM ODM1-T paper bot. Start IB Gateway (PAPER login) first, then double-click this before 16:30 Kigali (winter) / 15:30 (summer).
cd /d "%~dp0"
python scripts\ibkr_odm1t_bot.py --run --port 4002 --qty 1
pause
