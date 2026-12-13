"""One daily command for the demo forward record (owner request 2026-10-18). Run it once a day after your export:

    python scripts/forward_daily_all.py            (or double-click RUN_FORWARD_DAY.bat)

What it does:
  1. Imports every export in data/forward_bars/inbox/ into data/forward_bars/combined.csv (scripts/build_forward_bars.py).
  2. Prints TOMORROW'S ODM1-T PLAN: the exact opening-move threshold and the risk unit R, so at 15:35 Kigali you only
     compare the 09:34 close with two prices; no export is needed before the trade.
  3. Records the latest completed ODM1-T trade in reports/forward_ledger_odm1t.csv and checks the kill switch
     (scripts/odm1t_daily.py, the same functions as the backtest).
  4. With --all, also runs the CAA1, ODM1 and OER1 trackers (records only; strategies stay separate).
Rules are frozen (ODM1-T v23.132 V2). Never Yahoo data."""
import argparse, subprocess, sys
import numpy as np, pandas as pd
sys.stdout.reconfigure(line_buffering=True)                         # keep our lines in order with the trackers' output
sys.path.insert(0, 'scripts')
import build_forward_bars
from odm1t_daily import sessions_from_csv

ap = argparse.ArgumentParser()
ap.add_argument('--tz', default='America/New_York', help='timezone of exports without one (America/Chicago for CME time, UTC)')
ap.add_argument('--risk-usd', type=float, default=10.0, help='money you want to risk per ODM1-T trade')
ap.add_argument('--all', action='store_true', help='also run the CAA1, ODM1 and OER1 trackers')
ap.add_argument('--account', type=float, default=500.0, help='current account balance, for the high-growth sizing line (v23.199)')
a = ap.parse_args()

print('=== 1. Importing your exports ===')
path = build_forward_bars.main(['--tz', a.tz])

S = sessions_from_csv(path); days = sorted(S)
ms = [(S[d][3][4] / S[d][0][0] - 1) * 1e4 for d in days]
rng = [(S[d][1].max() - S[d][2].min()) / S[d][0][0] * 1e4 for d in days]
cut = float(np.quantile(np.abs(ms[-250:]), 2 / 3)); adr = float(np.median(rng[-20:]))
last = days[-1]; px = float(S[last][3][-1]); R_bp = 0.25 * adr
nxt = pd.bdate_range(last + pd.Timedelta(days=1), periods=1)[0]

print(f'\n=== 2. ODM1-T plan for the next session ({nxt.date()}, unless that is a market holiday) ===')
if (pd.Timestamp.now(tz='America/New_York').normalize().tz_localize(None) - last).days > 4:
    print(f'** WARNING: your data ends {last.date()}. Export the missing days first, or this plan is out of date. **')
print(f'Trade only if the 5-minute opening move is bigger than {cut:.1f} bp ({cut / 100:.3f}%).')
print(f'  At 09:34:59 NY (15:34:59 Kigali; 16:34:59 when New York is on winter time), read the 09:30 OPEN price (call it P) and the 09:34 CLOSE.')
print(f'  LONG  if 09:34 close > P x {1 + cut / 1e4:.5f}      SHORT if 09:34 close < P x {1 - cut / 1e4:.5f}      otherwise: no trade today.')
print(f'  Example with P = {px:,.2f}: long above {px * (1 + cut / 1e4):,.2f}, short below {px * (1 - cut / 1e4):,.2f}.')
print(f'Risk unit R = {R_bp:.1f} bp of the entry price (about {R_bp / 1e4 * px:.1f} MNQ points at {px:,.0f}).')
print(f'  Enter at market at 09:35 NY. Initial stop 1R away. After each 1-minute close: stop = best close -/+ 1R (only ever tighten).')
print(f'  Trailing options (v24.24): research rule above; or every 15 minutes set stop = best close -/+ 1R; or a broker trailing-stop order of {1.25 * R_bp / 1e4 * px:.1f} points (1.25R), set once at entry. Not a broker trailing stop at 1R.')
print(f'  Close any open trade at 15:59 NY.')
pts = R_bp / 1e4 * px
print(f'  Size for ${a.risk_usd:.0f} risk: ${a.risk_usd / pts:.3f} per point  (1 MNQ micro = $2/pt risks about ${2 * pts:,.0f}; a Nasdaq-100 CFD at $0.10/pt risks about ${0.1 * pts:,.2f}).')
print(f'  OPTIONAL demo variant ODM1-T-ADD (v23.183-v23.188, forward-only candidate): risk 3.5% of the account instead of 5%.')
print(f'    The first time a 1-minute close is {pts:.1f} points (1R) in your favour, add a SECOND equal position at the next minute\'s open.')
print(f'    Both positions share the same trailing stop (best close -/+ 1R) and the same 15:59 NY exit. Add only once per trade.')

# High-growth option (v23.199, forward-only): T-ADD with VXN-scaled risk, base 4% (C2). VXN from the free CBOE file, prior close only.
try:
    import urllib.request
    req = urllib.request.Request('https://cdn.cboe.com/api/global/us_indices/daily_prices/VXN_History.csv', headers={'User-Agent': 'Mozilla/5.0'})
    txt = urllib.request.urlopen(req, timeout=30).read().decode()
    if txt.startswith('DATE'): open('data/cboe/VXN_History_live.csv', 'w').write(txt)
except Exception as ex:
    print(f'  (VXN download failed: {type(ex).__name__}; using the last saved file)')
try:
    VX = pd.read_csv('data/cboe/VXN_History_live.csv'); VX['DATE'] = pd.to_datetime(VX.DATE); VX = VX.set_index('DATE').CLOSE.astype(float).sort_index()
    VX = VX[VX.index < nxt]; med = VX.iloc[-250:].median(); scale = float(np.clip(med / VX.iloc[-1], 0.5, 2.0))
    risk = a.account * 0.04 * scale
    print(f'  HIGH-GROWTH option (v23.199, demo first): T-ADD with VXN scaling, base 4%. VXN {VX.iloc[-1]:.2f} on {VX.index[-1].date()} vs 250-day median {med:.2f} -> scale {scale:.2f}.')
    print(f'    With a ${a.account:,.0f} account: risk ${risk:,.2f} per unit = ${risk / pts:.3f} per point; add the second equal unit at +1R ({pts:.1f} pts). Never above 5% x scale.')
except Exception as ex:
    print(f'  (high-growth line unavailable: {type(ex).__name__})')

print('\n=== 3. ODM1-T forward record ===')
subprocess.run([sys.executable, 'scripts/odm1t_daily.py', '--bars-csv', path, '--risk-usd', str(a.risk_usd)], check=False)
print('\n' + '=' * 70)
subprocess.run([sys.executable, 'scripts/ml/ml_shadow_daily.py', '--bars-csv', path], check=False)   # ML shadow (ML-005, Databento-only), records only (v24.5)
if a.all:
    print('\n=== 4. Other trackers (records only) ===')
    subprocess.run([sys.executable, 'scripts/paper_daily_run.py', '--bars-csv', path], check=False)
    subprocess.run([sys.executable, 'scripts/odm1_oer1_daily.py'], check=False)
