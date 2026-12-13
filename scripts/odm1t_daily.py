"""ODM1-T forward tracker (rule frozen v23.132 V2; equal-risk sizing v23.134/v23.138). Paper/demo record only.

Uses the SAME functions as the backtest (scripts/odm1t_levers.py: entries, sim, net_bp), so research and live cannot drift (RESEARCH_RULES.md §4.10).
Input: data/forward_bars/combined.csv (UTC 1-minute MNQ bars, 24h; built by scripts/build_forward_bars.py).
Output: prints the latest session's signal/result and appends completed forward trades (from 2026-06-01 = S1) to
reports/forward_ledger_odm1t.csv (append-only, one row per date).

Usage:  python scripts/odm1t_daily.py [--bars-csv PATH] [--risk-usd 10] [--parity] [--dry-run]

Kill switch (fixed 2026-10-18, before any forward trade; mean net R per trade after n trades = half the backtest mean
0.135R minus 1.645 x sd 1.27R / sqrt(n)): stop if below -0.263 / -0.166 / -0.123 / -0.080 R at 40 / 80 / 120 / 200 trades.
Power note: confirming the backtest edge needs about 550 trades (about 7 years); the realistic edge (about 0.075R) about
1,800. The forward record mainly catches gross failure and checks execution; it cannot prove the edge quickly."""
import argparse, os, sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import to_sessions
from odm1t_levers import entries, sim, E0, END
_src = open('scripts/odm1t_protected_add.py').read().split('\nA, B = load()')[0]; _ns = {}; exec(compile(_src, 'tadd', 'exec'), _ns)
TADD = _ns['tadd']                                                         # the exact v23.183 research function (research-live parity)
_ns2 = {}; exec(compile(open('scripts/tadd_time_confirmed.py').read().split(chr(10) + '# boundary')[0], 'tt', 'exec'), _ns2)
TT = _ns2['tadd_time']                                                     # v23.191 time-confirmed add (observation, shadow only)

KILL = {40: -0.263, 80: -0.166, 120: -0.123, 200: -0.080}
LEDGER = 'reports/forward_ledger_odm1t.csv'


def sessions_from_csv(path):
    X = pd.read_csv(path, index_col=0, parse_dates=True)
    X.index = pd.to_datetime(X.index, utc=True).tz_convert('America/New_York'); X = X[~X.index.duplicated()].sort_index()
    R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]
    return to_sessions(R, ['open', 'high', 'low', 'close'])


def trade_rows(S):
    T, _ = entries(S, 'B'); rows = []
    for t in T:
        o, h, l, c = t['a']; ep = o[E0]; R_pts = 0.25 * t['adr'] / 1e4 * ep
        legs = sim(t); x = legs[-1][1]; d = t['dir']
        net_pts = d * 0 + sum(x2 - e for e, x2 in legs) - 1.5 * len(legs)       # legs are in direction-mirrored space
        exit_i = END
        O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
        stop = O[E0] - R_pts; best = O[E0]
        for i in range(E0, END + 1):
            if L[i] <= stop: exit_i = i; break
            best = max(best, C[i]); stop = max(stop, best - R_pts)
        x2, u2, _, _ = TADD(t); e0m = O[E0]                                  # ODM1-T-ADD shadow record (forward-only candidate, v23.184)
        tadd_R = (x2 - e0m - 1.5) / R_pts + (((x2 - u2 - 1.5) / R_pts) if u2 is not None else 0.0)
        x3, u3, _, _ = TT(t)
        tt_R = (x3 - e0m - 1.5) / R_pts + (((x3 - u3 - 1.5) / R_pts) if u3 is not None else 0.0)
        rows.append(dict(date=str(t['day'].date()), direction='LONG' if d > 0 else 'SHORT', entry=round(ep, 2), R_pts=round(R_pts, 2),
                         initial_stop=round(ep - d * R_pts, 2), net_pts=round(net_pts, 2), net_R=round(net_pts / R_pts, 3),
                         tadd_added=u2 is not None, tadd_R=round(tadd_R, 3), tt_added=u3 is not None, tt_R=round(tt_R, 3),
                         exit_time=f"{9 + (30 + exit_i) // 60:02d}:{(30 + exit_i) % 60:02d}", exit_reason='stop/trail' if exit_i < END else '15:59 close'))
    return pd.DataFrame(rows)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--bars-csv', default='data/forward_bars/combined.csv'); ap.add_argument('--risk-usd', type=float, default=10.0)
    ap.add_argument('--parity', action='store_true'); ap.add_argument('--dry-run', action='store_true'); a = ap.parse_args()
    S = sessions_from_csv(a.bars_csv); D = trade_rows(S)
    if a.parity:                                                        # compare with the backtest engine's 2025 trades
        B = pd.read_csv('reports/odm1t_levers_trades.csv', parse_dates=['day']); B = B[(B.era == 'B') & (B.day.dt.year == 2025)]
        bt = set(B.day.dt.strftime('%Y-%m-%d')); fw = set(D[D.date.str.startswith('2025')].date)
        print(f"parity 2025: backtest trades {len(bt)}, tracker trades {len(fw)}, same days {len(bt & fw)}, only backtest {sorted(bt - fw)[:5]}, only tracker {sorted(fw - bt)[:5]}")
        m = D[D.date.isin(bt & fw)].set_index('date').net_pts / D[D.date.isin(bt & fw)].set_index('date').entry * 1e4
        bb = B.set_index(B.day.dt.strftime('%Y-%m-%d')).base
        dd = (m - bb.reindex(m.index)).abs()
        print(f"  net bp difference on shared days: median {dd.median():.3f}, max {dd.max():.3f}")
        return
    last = sorted(S)[-1]; today = D[D.date == str(last.date())]
    print(f"Bars through {last.date()}.")
    if today.empty: print('No ODM1-T signal on the last session.')
    for r in today.itertuples():
        size_usd_per_pt = a.risk_usd / r.R_pts
        from zoneinfo import ZoneInfo
        kig = pd.Timestamp(f'{r.date} 09:35', tz=ZoneInfo('America/New_York')).tz_convert(ZoneInfo('Africa/Kigali')).strftime('%H:%M')
        print(f"ODM1-T {r.direction} at 09:35 NY ({kig} Kigali), entry {r.entry}, R = {r.R_pts} pts, initial stop {r.initial_stop}."
              f" Trail: after each 1-minute close, stop = best close -/+ {r.R_pts} pts. Size for ${a.risk_usd:.0f} risk: ${size_usd_per_pt:.3f} per point"
              f" (MNQ micro = $2/pt). Result: {r.net_pts:+.2f} pts = {r.net_R:+.2f} R, exit {r.exit_time} ({r.exit_reason}).")
    if a.dry_run: return
    fwd = D[D.date >= '2026-06-01']
    old = pd.read_csv(LEDGER) if os.path.exists(LEDGER) else pd.DataFrame(columns=D.columns)
    new = fwd[~fwd.date.isin(old.date)]
    if len(new): pd.concat([old, new]).to_csv(LEDGER, index=False); print(f'appended {len(new)} forward trades to {LEDGER}')
    L = pd.read_csv(LEDGER) if os.path.exists(LEDGER) else pd.DataFrame()
    n = len(L)
    if n:
        mean = L.net_R.mean(); chk = [k for k in KILL if n >= k]; msg = f"ODM1-T forward: {n} trades, mean {mean:+.3f} R, total {L.net_R.sum():+.2f} R"
        if chk and mean < KILL[max(chk)]: msg += f"  ** KILL SWITCH: below {KILL[max(chk)]} R at {max(chk)} trades -> STOP **"
        print(msg)
    else:
        print('ODM1-T forward: no forward trades yet (needs demo/broker 1-minute exports from 2026-06-01 in data/forward_bars/inbox/).')


if __name__ == '__main__':
    main()
