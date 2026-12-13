"""Forward tracker for ODM1 and OER1 (rules frozen: ODM1 v23.102, OER1 v23.99). Paper record only.

Input: data/forward_bars/combined.csv (UTC, 24h 1-minute MNQ bars; built by scripts/build_forward_bars.py from owned
history + demo exports). Prints today's instructions and appends results to reports/forward_ledger_odm1_oer1.csv
(append-only; one row per strategy and date; never rewritten).

Usage:  python scripts/odm1_oer1_daily.py [--bars-csv PATH] [--date YYYY-MM-DD] [--dry-run]

Rules:
  ODM1: M = 09:34 close / 09:30 open - 1. If |M| > the 2/3 quantile of |M| over the prior 250 sessions -> FOLLOW
        sign(M): market order at the 09:35 open, exit at the 15:59 close. (Kigali: decide 15:35, enter by about 15:45.)
  OER1: E = 15:59 close / 15:29 close - 1. If E > the prior-250 2/3 quantile -> SHORT; if E < the 1/3 quantile -> LONG;
        enter at the 16:00 open, exit at the next session's 09:30 open. (Kigali: 22:00 entry, 15:30 next-day exit.)
Kill switches (fixed 2026-10-12, before any forward trade; mean net points per trade after n trades,
= half the backtest mean - 1.645 x sd / sqrt(n); they can only catch a gross failure, the sd is large):
  ODM1: -47.0 / -31.2 / -24.1 / -17.1 at 40 / 80 / 120 / 200 trades
  OER1: -33.8 / -22.8 / -17.9 / -13.0 at 40 / 80 / 120 / 200 trades
"""
import argparse, os
import numpy as np, pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument('--bars-csv', default='data/forward_bars/combined.csv')
ap.add_argument('--date', default=None)
ap.add_argument('--dry-run', action='store_true')
a = ap.parse_args()
LEDGER = 'reports/forward_ledger_odm1_oer1.csv'
KILL = {'ODM1': {40: -47.0, 80: -31.2, 120: -24.1, 200: -17.1}, 'OER1': {40: -33.8, 80: -22.8, 120: -17.9, 200: -13.0}}

X = pd.read_csv(a.bars_csv, index_col=0, parse_dates=True)
X.index = pd.to_datetime(X.index, utc=True).tz_convert('America/New_York'); X = X[~X.index.duplicated()].sort_index()
idx, O, C = X.index, X.open.values, X.close.values


def at(day, hhmm, kind):
    ts = pd.Timestamp(f'{day} {hhmm}', tz='America/New_York')
    if kind == 'close':
        i = idx.searchsorted(ts, side='right') - 1
        return C[i] if i >= 0 and ts - idx[i] <= pd.Timedelta(minutes=10) else np.nan
    i = idx.searchsorted(ts, side='left')
    return O[i] if i < len(idx) and idx[i] - ts <= pd.Timedelta(minutes=10) else np.nan


rth = X.between_time('09:30', '15:59'); cnt = rth.groupby(rth.index.date).size()
days = [d for d in sorted(cnt.index) if cnt[d] >= 380]
if a.date: days = [d for d in days if str(d) <= a.date]
S = pd.DataFrame({'day': days})
S['M'] = [(at(d, '09:34', 'close') / at(d, '09:30', 'open') - 1) * 1e4 for d in days]
S['E'] = [(at(d, '15:59', 'close') / at(d, '15:29', 'close') - 1) * 1e4 for d in days]
cutM = S.M.abs().shift(1).rolling(250, min_periods=120).quantile(2 / 3)
eq = S.E.shift(1).rolling(250, min_periods=120)
hiE, loE = eq.quantile(2 / 3), eq.quantile(1 / 3)
rows = []
for k, d in enumerate(days):
    nxt = days[k + 1] if k + 1 < len(days) else None
    if not np.isnan(cutM.iloc[k]) and abs(S.M.iloc[k]) > cutM.iloc[k]:
        dr = int(np.sign(S.M.iloc[k])); ep, xp = at(d, '09:35', 'open'), at(d, '15:59', 'close')
        rows.append(dict(strategy='ODM1', date=str(d), direction='LONG' if dr > 0 else 'SHORT', signal_bp=round(S.M.iloc[k], 2),
                         entry=ep, exit=xp, net_pts=round(dr * (xp - ep) - 1.5, 2) if not np.isnan(xp) else np.nan))
    if not np.isnan(hiE.iloc[k]) and (S.E.iloc[k] > hiE.iloc[k] or S.E.iloc[k] < loE.iloc[k]):
        dr = -1 if S.E.iloc[k] > hiE.iloc[k] else 1; ep = at(d, '16:00', 'open'); xp = at(nxt, '09:30', 'open') if nxt else np.nan
        rows.append(dict(strategy='OER1', date=str(d), direction='LONG' if dr > 0 else 'SHORT', signal_bp=round(S.E.iloc[k], 2),
                         entry=ep, exit=xp, net_pts=round(dr * (xp - ep) - 2.0, 2) if not np.isnan(xp) else np.nan))
R = pd.DataFrame(rows)
last = str(days[-1])
print(f"Bars through {idx[-1]}; last full session {last}")
today = R[R.date == last]
if today.empty:
    print('No ODM1/OER1 signal on', last)
for r in today.itertuples():
    when = '09:35 open -> 15:59 close' if r.strategy == 'ODM1' else '16:00 open -> next 09:30 open'
    print(f"{r.strategy} {r.direction} ({when}); signal {r.signal_bp:+.2f} bp; entry {r.entry}; result {r.net_pts if not pd.isna(r.net_pts) else 'open'}")
if not a.dry_run and not R.empty:
    old = pd.read_csv(LEDGER) if os.path.exists(LEDGER) else pd.DataFrame(columns=R.columns)
    first_fwd = '2026-06-01'                                    # forward record starts after the owned history (S1)
    new = R[(R.date >= first_fwd) & ~R.set_index(['strategy', 'date']).index.isin(old.set_index(['strategy', 'date']).index if len(old) else [])]
    new = new.dropna(subset=['net_pts'])                         # only completed trades are written
    if len(new):
        pd.concat([old, new]).to_csv(LEDGER, index=False); print(f'appended {len(new)} completed forward trades to {LEDGER}')
    L = pd.read_csv(LEDGER) if os.path.exists(LEDGER) else pd.DataFrame()
    for s in ('ODM1', 'OER1'):
        x = L[L.strategy == s].net_pts if len(L) else pd.Series(dtype=float)
        n = len(x); chk = [m for m in KILL[s] if n >= m]
        msg = f"{s}: {n} forward trades, mean {x.mean():+.2f} pt" if n else f"{s}: no forward trades yet"
        if chk and x.mean() < KILL[s][max(chk)]: msg += f"  ** KILL SWITCH: below {KILL[s][max(chk)]} at {max(chk)} trades -> STOP **"
        print(msg)
