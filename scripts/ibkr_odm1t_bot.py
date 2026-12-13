"""ODM1-T paper-trading bot for Interactive Brokers (PAPER ACCOUNTS ONLY). Rule frozen (v23.132), execution per v24.24:
market entry at 09:35 NY, broker trailing stop of 1.25R set once (R = 0.25 x ADR20), flat by 15:59 NY.

The SIGNAL uses the research functions themselves (scripts/odm1t_levers.entries), so the bot and the backtest cannot drift (RESEARCH_RULES.md §4.10).

Modes
  python scripts/ibkr_odm1t_bot.py --parity               offline: bot decision vs research decision on every recent day (no broker needed)
  python scripts/ibkr_odm1t_bot.py --simulate 2026-05-20  offline: one historical day through the full bot path with a fake broker
  python scripts/ibkr_odm1t_bot.py --check                connect to IB Gateway paper (port 4002), print account, contract and the last bars, place NO order
  python scripts/ibkr_odm1t_bot.py --run                  live paper day: wait for 09:35 NY, decide, trade, flatten at 15:59, write the journal

Safety
  - Refuses to trade unless the account id starts with "DU" (IBKR paper accounts). There is no live-money mode.
  - Kill switch from the rule card (mean R below -0.263 / -0.166 / -0.123 / -0.080 after 40 / 80 / 120 / 200 trades): no new trades.
  - One trade a day at most; quantity fixed (default 1 micro).
Data note: IBKR futures bars are not roll-adjusted; the signal uses ratios (move / open, range / open), which roll adjustment barely changes.
Historical and live MNQ bars at IBKR need the CME market-data subscription on the account (the paper account shares it)."""
import argparse, math, os, sys, time
from datetime import datetime, timedelta
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts'); sys.path.insert(0, '.')
from zoneinfo import ZoneInfo
from odm1t_levers import entries, E0, END
from two_era_rule_library import to_sessions

NY, KGL = ZoneInfo('America/New_York'), ZoneInfo('Africa/Kigali')
TICK, TRAIL_K, COST = 0.25, 1.25, 1.5
HIST = 'data/forward_bars/combined.csv'              # owned history + broker exports (scripts/build_forward_bars.py)
BOT_BARS = 'data/forward_bars/ibkr_bars.csv'         # RTH 1-minute bars the bot downloads itself
JOURNAL = 'reports/paper_journal_odm1t.csv'
KILL = {40: -0.263, 80: -0.166, 120: -0.123, 200: -0.080}


# ---------------- data ----------------
def load_history():
    frames = []
    for p in (HIST, BOT_BARS):
        if os.path.exists(p):
            X = pd.read_csv(p, index_col=0, parse_dates=True); X.index = pd.to_datetime(X.index, utc=True); frames.append(X[['open', 'high', 'low', 'close']])
    X = pd.concat(frames).sort_index(); X = X[~X.index.duplicated(keep='last')]
    X.index = X.index.tz_convert('America/New_York'); R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]
    S = to_sessions(R, ['open', 'high', 'low', 'close'])
    return {d: v for d, v in S.items() if len(v[3]) == 390}            # full sessions only (half days excluded, as in research)


def decide(S_hist, today, first5):
    """Research decision for `today` given complete prior sessions and today's first five 1-minute bars (o,h,l,c arrays of length 5)."""
    S = {d: v for d, v in S_hist.items() if d < today}
    pad = lambda x: np.concatenate([x, np.full(390 - len(x), x[-1])])  # today's later bars are never read by the signal (only c[4], o[0], o[5] at entry)
    S[today] = tuple(pad(np.asarray(x, float)) for x in first5)
    T, _ = entries(S, 'B')
    t = next((x for x in T if x['day'] == today), None)
    if t is None: return None
    return dict(direction=int(t['dir']), adr_bp=float(t['adr']), move_bp=float((first5[3][4] / first5[0][0] - 1) * 1e4))


# ---------------- journal and kill switch ----------------
def journal():
    return pd.read_csv(JOURNAL) if os.path.exists(JOURNAL) else pd.DataFrame()


def kill_switch_on():
    J = journal(); J = J[J.get('net_R', pd.Series(dtype=float)).notna()] if len(J) else J
    if len(J) == 0: return False
    n = len(J); m = J.net_R.astype(float).mean()
    for k, lim in sorted(KILL.items()):
        if n >= k and m < lim: print(f'KILL SWITCH: mean {m:+.3f}R after {n} trades is below {lim} at {k}'); return True
    return False


def write_row(row):
    J = journal(); J = pd.concat([J, pd.DataFrame([row])], ignore_index=True)
    os.makedirs(os.path.dirname(JOURNAL), exist_ok=True); J.to_csv(JOURNAL, index=False)


def rnd(x): return round(round(x / TICK) * TICK, 2)


# ---------------- offline modes ----------------
def native_trail_day(o, h, l, c, d, trail):
    """Fake broker: entry at the 09:35 open, trailing stop `trail` points behind the best price, conservative inside a bar."""
    O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c); e = O[E0]; stop = e - trail; best = e
    for i in range(E0, END + 1):
        if O[i] <= stop: return d * O[i], i
        best = max(best, H[i]); s2 = max(stop, best - trail)
        if L[i] <= s2: return d * s2, i
        stop = s2
    return d * C[END], END


def parity(n_days=150):
    S = load_history(); days = sorted(S)[-n_days:]
    T, _ = entries(S, 'B'); research = {t['day']: (int(t['dir']), round(float(t['adr']), 6)) for t in T}
    bad = 0; sig = 0
    for d in days:
        o, h, l, c = S[d]; got = decide(S, d, (o[:5], h[:5], l[:5], c[:5]))
        mine = (got['direction'], round(got['adr_bp'], 6)) if got else None
        ref = research.get(d)
        sig += ref is not None
        if mine != ref: bad += 1; print('MISMATCH', d.date(), mine, ref)
    print(f'parity: {len(days)} sessions ({days[0].date()} to {days[-1].date()}), research signals {sig}, mismatches {bad}')
    return bad == 0


def simulate(day):
    S = load_history(); d = pd.Timestamp(day)
    if d not in S: print('no full session for', day); return
    o, h, l, c = S[d]; dec = decide(S, d, (o[:5], h[:5], l[:5], c[:5]))
    print(f'{day}: 09:30 open {o[0]:.2f}, 09:34 close {c[4]:.2f}, move {(c[4] / o[0] - 1) * 1e4:+.2f} bp')
    if not dec: print('no signal: no trade'); return
    e = o[E0]; R = 0.25 * dec['adr_bp'] / 1e4 * e; trail = rnd(TRAIL_K * R)
    x, i = native_trail_day(o, h, l, c, dec['direction'], trail)
    net = dec['direction'] * (x - e) - COST
    print(f"signal {'LONG' if dec['direction'] > 0 else 'SHORT'} | entry {e:.2f} | R {R:.2f} pt | trailing stop {trail:.2f} pt (initial stop {e - dec['direction'] * trail:.2f}) | "
          f"exit {x:.2f} at {9 + (30 + i) // 60:02d}:{(30 + i) % 60:02d} NY | net {net:+.2f} pt = {net / R:+.3f}R = ${2 * net:+.2f} per micro")


# ---------------- live paper modes ----------------
def connect(port):
    from ib_async import IB
    ib = IB(); ib.connect('127.0.0.1', port, clientId=17, timeout=20)
    acct = ib.managedAccounts()
    print('connected; accounts:', acct)
    if not acct or not all(a.startswith('DU') for a in acct):
        ib.disconnect(); raise SystemExit('REFUSED: not a paper account (paper ids start with "DU"). This bot only trades paper accounts.')
    return ib


def front_month(ib):
    from ib_async import Future
    cds = ib.reqContractDetails(Future(symbol='MNQ', exchange='CME', currency='USD'))
    today = datetime.now(NY).date()
    live = [cd.contract for cd in cds if datetime.strptime(cd.contract.lastTradeDateOrContractMonth[:8], '%Y%m%d').date() > today + timedelta(days=8)]
    c = min(live, key=lambda k: k.lastTradeDateOrContractMonth); ib.qualifyContracts(c)
    print('contract:', c.localSymbol, c.lastTradeDateOrContractMonth); return c


def bars_today(ib, contract):
    b = ib.reqHistoricalData(contract, endDateTime='', durationStr='1800 S', barSizeSetting='1 min', whatToShow='TRADES', useRTH=True, formatDate=2)
    X = pd.DataFrame([dict(t=pd.Timestamp(x.date).tz_convert(NY), open=x.open, high=x.high, low=x.low, close=x.close) for x in b]).set_index('t')
    return X


def fill_missing_days(ib, contract, S):
    """Download complete RTH sessions missing since the last full session in history (paced), save to BOT_BARS."""
    last = max(S); day = last + timedelta(days=1); today = pd.Timestamp(datetime.now(NY).date()); new = []
    while day < today:
        if day.dayofweek < 5:
            end = (day + timedelta(hours=16, minutes=5)).tz_localize(NY).tz_convert('UTC').strftime('%Y%m%d-%H:%M:%S')
            b = ib.reqHistoricalData(contract, endDateTime=end, durationStr='1 D', barSizeSetting='1 min', whatToShow='TRADES', useRTH=True, formatDate=2)
            for x in b: new.append(dict(t=pd.Timestamp(x.date).tz_convert('UTC'), open=x.open, high=x.high, low=x.low, close=x.close))
            ib.sleep(11)                                                  # stay under IBKR's historical-data pacing limit
        day += timedelta(days=1)
    if new:
        N = pd.DataFrame(new).set_index('t')
        if os.path.exists(BOT_BARS): N = pd.concat([pd.read_csv(BOT_BARS, index_col=0, parse_dates=True), N])
        N = N[~N.index.duplicated(keep='last')].sort_index(); N.to_csv(BOT_BARS); print(f'downloaded {len(new)} bars for missing days')


def wait_until(hh, mm, ss=0):
    while True:
        now = datetime.now(NY); tgt = now.replace(hour=hh, minute=mm, second=ss, microsecond=0)
        if now >= tgt: return
        time.sleep(min(30, (tgt - now).total_seconds()))


def check(port):
    ib = connect(port); c = front_month(ib); X = bars_today(ib, c)
    print(X.tail(5) if len(X) else 'no bars returned (market closed, or the CME data subscription is missing)')
    print('summary:', ib.accountSummary()[:3]); ib.disconnect(); print('check done: no order was placed')


def run(port, qty):
    from ib_async import MarketOrder, Order
    if kill_switch_on(): return
    today = pd.Timestamp(datetime.now(NY).date())
    J = journal()
    if len(J) and str(today.date()) in set(J.date.astype(str)): print('already traded or logged today'); return
    ib = connect(port); c = front_month(ib); S = load_history(); fill_missing_days(ib, c, S); S = load_history()
    print(f"waiting for 09:35:02 NY ({datetime.now(NY).replace(hour=9, minute=35).astimezone(KGL):%H:%M} Kigali)"); wait_until(9, 35, 2)
    X = bars_today(ib, c); X = X[X.index.date == today.date()]
    want = [today.tz_localize(NY) + timedelta(hours=9, minutes=30 + k) for k in range(5)]
    if not all(w in X.index for w in want):
        write_row(dict(date=str(today.date()), note='first five bars missing: no trade')); ib.disconnect(); return
    f5 = X.loc[want]; dec = decide(S, today, tuple(f5[k].values for k in ('open', 'high', 'low', 'close')))
    if not dec:
        write_row(dict(date=str(today.date()), note='no signal', move_bp=round((f5.close.iloc[4] / f5.open.iloc[0] - 1) * 1e4, 2))); ib.disconnect(); return
    side = 'BUY' if dec['direction'] > 0 else 'SELL'; opp = 'SELL' if side == 'BUY' else 'BUY'
    ref = f5.close.iloc[4]; R = 0.25 * dec['adr_bp'] / 1e4 * ref; trail = rnd(TRAIL_K * R)
    parent = MarketOrder(side, qty); parent.transmit = False; pt = ib.placeOrder(c, parent)
    child = Order(action=opp, orderType='TRAIL', totalQuantity=qty, auxPrice=trail, trailStopPrice=rnd(ref - dec['direction'] * trail),
                  parentId=parent.orderId, tif='DAY', transmit=True)
    ct = ib.placeOrder(c, child)
    for _ in range(60):
        ib.sleep(1)
        if pt.orderStatus.status == 'Filled': break
    entry = pt.orderStatus.avgFillPrice; print(f'{side} {qty} filled at {entry}; trailing stop {trail} pt')
    row = dict(date=str(today.date()), contract=c.localSymbol, direction='LONG' if side == 'BUY' else 'SHORT', qty=qty, move_bp=round(dec['move_bp'], 2),
               adr_bp=round(dec['adr_bp'], 2), R_pts=round(R, 2), trail_pts=trail, entry=entry, entry_time=datetime.now(NY).strftime('%H:%M:%S'))
    wait_until(15, 59, 0)
    if ct.orderStatus.status not in ('Filled',):
        ib.cancelOrder(child); ib.sleep(2)
        pos = [p for p in ib.positions() if p.contract.conId == c.conId and p.position != 0]
        if pos:
            ex = ib.placeOrder(c, MarketOrder(opp, abs(int(pos[0].position))))
            for _ in range(30):
                ib.sleep(1)
                if ex.orderStatus.status == 'Filled': break
            exit_px, why = ex.orderStatus.avgFillPrice, '15:59 close'
        else: exit_px, why = ct.orderStatus.avgFillPrice, 'trail'
    else: exit_px, why = ct.orderStatus.avgFillPrice, 'trail'
    net = dec['direction'] * (exit_px - entry) * 1.0 - COST
    row.update(exit=exit_px, exit_reason=why, exit_time=datetime.now(NY).strftime('%H:%M:%S'), net_pts=round(net, 2), net_R=round(net / R, 3), usd=round(2 * net * qty, 2))
    write_row(row); print('journal:', row); ib.disconnect()


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--parity', action='store_true'); ap.add_argument('--simulate'); ap.add_argument('--check', action='store_true'); ap.add_argument('--run', action='store_true')
    ap.add_argument('--port', type=int, default=4002); ap.add_argument('--qty', type=int, default=1)
    a = ap.parse_args()
    if a.parity: parity()
    elif a.simulate: simulate(a.simulate)
    elif a.check: check(a.port)
    elif a.run: run(a.port, a.qty)
    else: ap.print_help()
