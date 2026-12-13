"""WSGTA method backtest on MNQ (v22.509) -- the owner's named academy, coded from its own public teaching.

Rules transcribed from Wall Street Global Trading Academy masterclass transcripts (YouTube @wsgta, 2025-2026 replays,
fetched 2026-09-28) and its public course curriculum (paywalled lecture bodies not accessed):
- Chart: 5-minute bars; EMAs 9/15/30/65/200 ("in order of strength"); floor pivot points; RSI(14);
  previous-day high/low; ORB (first 5-minute bar); ATR = mean true range of the last 14 five-minute bars.
- Stop = 1 ATR ("whatever the ATR is, that is what you use for your stop order"); take part off quickly (~half the ATR),
  raise the stop to break even, aim for about the ATR on the rest ("not here to hit home runs").
- No trading 11:45-13:00 except trend trades. Levels: "the first time we hit it" is the only good trade.
- Setups: TREND (in an up/down trend, buy/short the pullback to the 9 or 15 EMA; hold part until a 5m close through the
  15 EMA), REGULAR MA (fade the first touch of a 30/65/200 EMA, pivot or prior-day H/L after a >=2 ATR approach
  -- "I want a 10-point move to hit something" with a 5-point ATR), FAR FROM MA (5m RSI <20 / >80, then the first
  green/red 1-minute bar -> market entry, stop at that bar's low/high), MOMENTUM (5m close through the 200 EMA or the
  ORB, in the break direction), DOUBLE BOTTOM/TOP (retest of the session low/high within 0.25 ATR, >=30 min later,
  bar closes back in the reversal direction).

Pre-registered harness (fixed before any result): RTH 09:35-15:30 entries, flat 15:59; 24h bars for indicators (as their
charts); fills simulated on 1-minute bars, stop checked before target in the same bar, stops filled at the worse of the
stop and the bar open (gap-aware); cost 1.5 pt round turn per contract; one position per setup at a time; sessions with a
>1.5% open-vs-prior-close gap skipped (roll/splice guard). DEV 2020-22, VAL 2023-25, fresh 2026 Jan-May.
Survival as v22.508: same sign and p<.05 in both DEV and VAL, net-positive both. Sensitivity: 0.75 ATR stop (their
alternative), and exit-independent 15-minute signed gross return from entry.
"""
import os, sys, pickle
from datetime import date, time
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, '.')

COST = 1.5
CACHE = 'reports/_intraday_cache/mnq_1m_24h.pkl'


def load():
    if os.path.exists(CACHE): return pickle.load(open(CACHE, 'rb'))
    from engine.corpus import load_continuous_front_month as L
    parts = []
    for y in range(2020, 2026):
        d = L(start=date(y, 1, 1), end=date(y, 12, 31))[['open', 'high', 'low', 'close', 'volume']]
        parts.append(d.tz_convert('America/New_York'))
    old = pd.concat(parts); old = old[~old.index.duplicated()]
    m = pd.read_parquet('reports/_mbo_cache/flow_2026_true_ohlc.parquet')
    m['ts'] = pd.to_datetime(m['minute'], utc=True).dt.tz_convert('America/New_York')
    m = m.assign(volume=m.buy_vol + m.sell_vol).set_index('ts')[['open', 'high', 'low', 'close', 'volume']].sort_index()
    out = {'old': old, 'new': m}
    pickle.dump(out, open(CACHE, 'wb')); return out


def indicators(m1):
    b = m1.resample('5min', label='left', closed='left').agg(
        {'open': 'first', 'high': 'max', 'low': 'min', 'close': 'last', 'volume': 'sum'}).dropna()
    for n in [9, 15, 30, 65, 200]: b[f'e{n}'] = b.close.ewm(span=n, adjust=False).mean()
    pc = b.close.shift()
    tr = np.maximum(b.high - b.low, np.maximum((b.high - pc).abs(), (b.low - pc).abs()))
    b['atr'] = tr.rolling(14).mean()
    d = b.close.diff(); up = d.clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1 / 14, adjust=False).mean()
    b['rsi'] = 100 - 100 / (1 + up / dn.replace(0, np.nan))
    b['end'] = b.index + pd.Timedelta(minutes=5)   # a 5-min bar is known at its end
    return b


def simulate(m, k, d, entry, stop_px, atr, trail=None, t1=.5, t2=1.0):
    """m: dict of 1-min arrays for the session; k: index of the first bar AFTER entry. Returns net pts per contract."""
    o, h, l, c = m['o'], m['h'], m['l'], m['c']
    tgt1 = entry + d * t1 * atr; tgt2 = entry + d * t2 * atr
    stop = stop_px; half = False; pnl = 0.0
    for i in range(k, len(c)):
        # stop first (conservative)
        if (d == 1 and l[i] <= stop) or (d == -1 and h[i] >= stop):
            fill = min(stop, o[i]) if d == 1 else max(stop, o[i])
            return pnl + (0.5 if half else 1.0) * d * (fill - entry) - COST, i
        if not half and ((d == 1 and h[i] >= tgt1) or (d == -1 and l[i] <= tgt1)):
            half = True; pnl += 0.5 * d * (tgt1 - entry); stop = entry
            continue
        if half and trail is None and ((d == 1 and h[i] >= tgt2) or (d == -1 and l[i] <= tgt2)):
            return pnl + 0.5 * d * (tgt2 - entry) - COST, i
        if half and trail is not None and trail(i): return pnl + 0.5 * d * (c[i] - entry) - COST, i
        if m['t'][i] >= time(15, 59): break
    i = len(c) - 1
    return pnl + (0.5 if half else 1.0) * d * (c[i] - entry) - COST, i


def run(stop_mult=1.0):
    data = load(); trades = []
    for key in ['old', 'new']:
        m1 = data[key]; b = indicators(m1)
        # map every 1-min bar to the last COMPLETED 5-min bar
        bi = b.set_index('end')
        rth = m1[(m1.index.time >= time(9, 30)) & (m1.index.time <= time(15, 59))]
        days = sorted(set(rth.index.date)); prev = None
        for dd in days:
            g = rth[rth.index.date == dd]
            if len(g) < 380: prev = g; continue
            if prev is None or (key == 'new' and dd < date(2026, 1, 6)): prev = g; continue   # 2026 EMA warm-up
            pc, ph, pl = prev.close.iloc[-1], prev.high.max(), prev.low.min(); prev_g = prev; prev = g
            if abs(g.open.iloc[0] / pc - 1) > .015: continue
            P = (ph + pl + pc) / 3; piv = {'P': P, 'R1': 2 * P - pl, 'S1': 2 * P - ph, 'R2': P + ph - pl, 'S2': P - (ph - pl)}
            pos = bi.index.searchsorted(g.index, side='right') - 1   # last COMPLETED 5-min bar (end <= t)
            ind = bi.iloc[np.maximum(pos, 0)]
            M = dict(o=g.open.to_numpy(), h=g.high.to_numpy(), l=g.low.to_numpy(), c=g.close.to_numpy(), t=g.index.time)
            E = {n: ind[f'e{n}'].to_numpy() for n in [9, 15, 30, 65, 200]}; A = ind.atr.to_numpy(); RSI = ind.rsi.to_numpy()
            C5 = ind.close.to_numpy(); isend = np.array([t.minute % 5 == 0 for t in g.index])  # minute at which a new 5m bar completed
            T = g.index.time; o, h, l, c = M['o'], M['h'], M['l'], M['c']
            ok = lambda i, trend=False: time(9, 35) <= T[i] <= time(15, 30) and (trend or not (time(11, 45) <= T[i] < time(13, 0)))
            busy = {s: -1 for s in ['TREND', 'REGMA', 'FARMA', 'MOM200', 'ORB', 'DBL']}
            touched = set(); orb_h, orb_l = h[:5].max(), l[:5].min(); orb_done = False; m200_side = None

            def take(s, i, d, entry, stop_px, trail=None):
                a = A[i]
                if not np.isfinite(a) or a <= 0: return
                net, j = simulate(M, i + 1, d, entry, stop_px, a, trail)
                f15 = d * (c[min(i + 15, len(c) - 1)] - entry)
                trades.append(dict(setup=s, day=dd, t=T[i], dir=d, entry=entry, atr=a, net=net, fwd15=f15))
                busy[s] = j

            for i in range(5, len(c) - 1):
                a = A[i]
                if not np.isfinite(a): continue
                # --- TREND: pullback to the 9/15 EMA inside an ordered trend (limit fill at the EMA)
                if i > busy['TREND'] and ok(i, True):
                    up = C5[i] > E[9][i] > E[15][i] > E[30][i] > E[65][i]; dn = C5[i] < E[9][i] < E[15][i] < E[30][i] < E[65][i]
                    if up and l[i] <= E[9][i]:
                        e15 = E[15]; take('TREND', i, 1, min(o[i], E[9][i]), min(o[i], E[9][i]) - stop_mult * a,
                                          trail=lambda j, e15=e15: isend[j] and C5[j] < e15[j])
                    elif dn and h[i] >= E[9][i]:
                        e15 = E[15]; take('TREND', i, -1, max(o[i], E[9][i]), max(o[i], E[9][i]) + stop_mult * a,
                                          trail=lambda j, e15=e15: isend[j] and C5[j] > e15[j])
                # --- REGULAR MA / level trade: first touch after a >=2 ATR approach, fade
                if i > busy['REGMA'] and ok(i) and i >= 30:
                    lv = {'e30': E[30][i], 'e65': E[65][i], 'e200': E[200][i], 'PDH': ph, 'PDL': pl, **piv}
                    for name, L in lv.items():
                        if name in touched: continue
                        from_above = c[i - 1] > L and l[i] <= L and h[max(0, i - 30):i].max() - L >= 2 * a
                        from_below = c[i - 1] < L and h[i] >= L and L - l[max(0, i - 30):i].min() >= 2 * a
                        if from_above or from_below:
                            touched.add(name); d = 1 if from_above else -1
                            ent = min(o[i], L) if d == 1 else max(o[i], L)
                            take('REGMA', i, d, ent, ent - d * stop_mult * a); break
                        if (c[i - 1] > L >= l[i]) or (c[i - 1] < L <= h[i]): touched.add(name)
                # --- FAR FROM MA: 5m RSI extreme, then first 1-min reversal bar (entry at its close, stop its extreme)
                if i > busy['FARMA'] and ok(i):
                    if RSI[i] < 20 and c[i] > o[i]: take('FARMA', i, 1, c[i], l[i] - .25)
                    elif RSI[i] > 80 and c[i] < o[i]: take('FARMA', i, -1, c[i], h[i] + .25)
                # --- MOMENTUM: 5m close through the 200 EMA
                if isend[i] and i > busy['MOM200'] and ok(i):
                    side = np.sign(C5[i] - E[200][i])
                    if m200_side is not None and side != 0 and side != m200_side:
                        take('MOM200', i, int(side), c[i], c[i] - side * stop_mult * a)
                    if side != 0: m200_side = side
                # --- ORB: first 5m close outside the 09:30-09:35 box
                if not orb_done and isend[i] and i >= 5 and i > busy['ORB'] and ok(i):
                    if C5[i] > orb_h: take('ORB', i, 1, c[i], c[i] - stop_mult * a); orb_done = True
                    elif C5[i] < orb_l: take('ORB', i, -1, c[i], c[i] + stop_mult * a); orb_done = True
                # --- DOUBLE BOTTOM / TOP: retest of the session extreme set >=30 min earlier, reversal bar
                if i > busy['DBL'] and ok(i) and i >= 40:
                    lo_i = int(np.argmin(l[:i - 30])); hi_i = int(np.argmax(h[:i - 30]))
                    lo, hi = l[lo_i], h[hi_i]
                    if l[i] <= lo + .25 * a and l[i] >= lo - .25 * a and l[i - 30:i].min() > lo - .25 * a and c[i] > o[i] and c[i] > lo:
                        take('DBL', i, 1, c[i], c[i] - stop_mult * a)
                    elif h[i] >= hi - .25 * a and h[i] <= hi + .25 * a and h[i - 30:i].max() < hi + .25 * a and c[i] < o[i] and c[i] < hi:
                        take('DBL', i, -1, c[i], c[i] + stop_mult * a)
    return pd.DataFrame(trades)


def blk(d): return 'DEV' if d.year <= 2022 else ('VAL' if d.year <= 2025 else 'F26')


def report(T, label):
    T = T.copy(); T['blk'] = T.day.map(blk); rows = []
    for s, g in T.groupby('setup'):
        r = {'setup': s}
        for b in ['DEV', 'VAL', 'F26']:
            x = g[g.blk == b]
            r[f'{b}_n'] = len(x); r[f'{b}_net'] = x.net.mean(); r[f'{b}_win'] = (x.net > 0).mean()
            r[f'{b}_p'] = stats.ttest_1samp(x.net, 0).pvalue if len(x) > 2 else np.nan
            r[f'{b}_f15'] = x.fwd15.mean()
        r['SURVIVES'] = bool(r['DEV_net'] > 0 and r['VAL_net'] > 0 and r['DEV_p'] < .05 and r['VAL_p'] < .05)
        rows.append(r)
    o = pd.DataFrame(rows)
    print(f'\n== {label}'); print(o.round(3).to_string(index=False)); return o


if __name__ == '__main__':
    pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)
    T1 = run(1.0); T1.to_csv('reports/wsgta_trades_stop1atr.csv', index=False); O1 = report(T1, 'stop = 1.0 ATR (primary)')
    T2 = run(.75); T2.to_csv('reports/wsgta_trades_stop075atr.csv', index=False); O2 = report(T2, 'stop = 0.75 ATR (sensitivity)')
    O1.to_csv('reports/wsgta_summary_stop1atr.csv', index=False); O2.to_csv('reports/wsgta_summary_stop075atr.csv', index=False)
