"""Intraday setup matrix (v22.508): one pass, one harness, across the intraday families trading educators teach.

Pre-registered before any result was seen (rules, thresholds, holds, split, cost, survival rule all fixed here):
- Data: RTH sessions cache (reports/_intraday_cache/rth_days.pkl): Databento MNQ 1-minute 2020-2025, MBO-reconstructed Jan-May 2026.
- Each rule gives at most ONE trade per session: entry at the close of bar i, exit at the close of bar j, no stop
  (the v22.486 exit study found no stop/trail that helps), cost 1.5 pt round turn.
- Each rule is ONE test of the signed gross return in its CONTINUATION direction (fade = the mirror, not a second test).
- ATR = mean of the prior 20 RTH session ranges (causal). Rules using the prior close are skipped on sessions whose
  open is >1.5% from the prior close (roll/splice guard, as in the CAA1 2026 replay).
- DEV 2020-2022, VAL 2023-2025, fresh 2026 Jan-May. A rule SURVIVES only if DEV and VAL gross means have the same sign,
  each is significant (p<0.05, t-test), and the traded side is net-positive after 1.5 pt in BOTH blocks. Holm over
  the family on the pooled 2020-2025 p-value is also reported.
- Separate family: 13 half-hour time-of-day drift buckets (long, gross), same survival rule.
"""
import pickle, sys
import numpy as np, pandas as pd
from scipy import stats

COST = 1.5
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
days = sorted(D)
A = {k: {c: D[k][c].to_numpy(float) for c in ['open', 'high', 'low', 'close', 'volume']} for k in days}
N = 390


def first(cond_iter):
    for x in cond_iter:
        if x is not None:
            return x
    return None


def rng_break(g, lo_bar, hi_bar, s, e, hold):
    """First close outside the [lo_bar,hi_bar] range between bars s..e -> (i, dir, i+hold)."""
    h = g['high'][lo_bar:hi_bar + 1].max(); l = g['low'][lo_bar:hi_bar + 1].min(); c = g['close']
    for i in range(s, min(e, len(c) - 1) + 1):
        if c[i] > h: return i, 1, min(i + hold, len(c) - 1), h, l
        if c[i] < l: return i, -1, min(i + hold, len(c) - 1), h, l
    return None


def rng_fail(g, lo_bar, hi_bar, s, e, hold, within=15):
    """First break (as above) then a close back inside within `within` bars -> trade the FADE; continuation dir = break dir."""
    b = rng_break(g, lo_bar, hi_bar, s, e, hold)
    if b is None: return None
    i, d, _, h, l = b; c = g['close']
    for j in range(i + 1, min(i + within, len(c) - 1) + 1):
        if l <= c[j] <= h: return j, -d, min(j + hold, len(c) - 1)
    return None


def level_break(g, hi, lo, s, e, hold):
    c = g['close']
    for i in range(s, min(e, len(c) - 1) + 1):
        if c[i] > hi: return i, 1, min(i + hold, len(c) - 1)
        if c[i] < lo: return i, -1, min(i + hold, len(c) - 1)
    return None


def level_fail(g, hi, lo, s, e, hold, within=15):
    b = level_break(g, hi, lo, s, e, hold)
    if b is None: return None
    i, d, _ = b; c = g['close']; lvl = hi if d == 1 else lo
    for j in range(i + 1, min(i + within, len(c) - 1) + 1):
        if (d == 1 and c[j] < lvl) or (d == -1 and c[j] > lvl): return j, -d, min(j + hold, len(c) - 1)
    return None


def vwap(g):
    tp = (g['high'] + g['low'] + g['close']) / 3; v = np.maximum(g['volume'], 1)
    return np.cumsum(tp * v) / np.cumsum(v)


# Each rule returns (entry_bar, TRADED direction, exit_bar, continuation_sign) or None.
# continuation_sign: +1 if the traded direction IS the continuation direction, -1 if it is the fade.
def R(fn, cont=1):
    def w(g, x):
        r = fn(g, x)
        return None if r is None else (r[0], r[1], r[2], cont)
    return w

RULES = {
 'ORB15 break (cont, 60m)':            R(lambda g, x: rng_break(g, 0, 14, 15, 149, 60)),
 'ORB15 failed break (fade, 60m)':     R(lambda g, x: rng_fail(g, 0, 14, 15, 149, 60), -1),
 'ORB30 break (cont, 60m)':            R(lambda g, x: rng_break(g, 0, 29, 30, 149, 60)),
 'ORB30 failed break (fade, 60m)':     R(lambda g, x: rng_fail(g, 0, 29, 30, 149, 60), -1),
 'Opening drive 15m >.25ATR (cont to 11:00)': R(lambda g, x: (lambda m: (14, int(np.sign(m)), 89) if abs(m) > .25 * x['atr'] else None)(g['close'][14] - g['open'][0])),
 'Gap >.3ATR (cont 09:30->10:30)':     R(lambda g, x: None if x['guard'] else (lambda m: (0, int(np.sign(m)), 59) if abs(m) > .3 * x['atr'] else None)(g['open'][0] - x['pc'])),
 'VWAP stretch >.6ATR 10:30-15:00 (cont, 30m)': R(lambda g, x: (lambda vw: first((i, int(np.sign(g['close'][i] - vw[i])), i + 30) if abs(g['close'][i] - vw[i]) > .6 * x['atr'] else None for i in range(60, 330)))(vwap(g))),
 'VWAP reclaim after >=60 bars other side (cont, 30m)': R(lambda g, x: vwap_reclaim(g)),
 'IB (1st hour) break (cont, 60m)':    R(lambda g, x: rng_break(g, 0, 59, 60, 269, 60)),
 'IB failed break (fade, 60m)':        R(lambda g, x: rng_fail(g, 0, 59, 60, 269, 60), -1),
 'Prior-day H/L break (cont, 60m)':    R(lambda g, x: None if x['guard'] else level_break(g, x['ph'], x['pl'], 0, 329, 60)),
 'Prior-day H/L failed break (fade, 60m)': R(lambda g, x: None if x['guard'] else level_fail(g, x['ph'], x['pl'], 0, 329, 60), -1),
 'Trend day at 12:00 (extreme of range, cont to close)': R(lambda g, x: trend_day(g, x)),
 'Intraday momentum: prior close->10:00 sign -> 15:30-16:00': R(lambda g, x: None if x['guard'] else (359, int(np.sign(g['close'][29] - x['pc'])) or None, 389) if g['close'][29] != x['pc'] else None),
 'Morning (09:30-12:00) sign -> 12:00-close': R(lambda g, x: (149, int(np.sign(g['close'][149] - g['open'][0])), 389) if g['close'][149] != g['open'][0] else None),
 'Day (09:30-15:00) sign -> last hour': R(lambda g, x: (329, int(np.sign(g['close'][329] - g['open'][0])), 389) if g['close'][329] != g['open'][0] else None),
 'Midday compression (11:30-13:30 range <.25ATR) break (cont, 60m)': R(lambda g, x: rng_break(g, 120, 239, 240, 329, 60) if (g['high'][120:240].max() - g['low'][120:240].min()) < .25 * x['atr'] else None),
 'Volume spike bar >4x (cont, 15m)':   R(lambda g, x: vol_spike(g)),
}


def vwap_reclaim(g):
    vw = vwap(g); c = g['close']; side = np.sign(c - vw); run = 0
    for i in range(1, 330):
        if side[i] != 0 and side[i] == side[i - 1]: run += 1
        else:
            if run >= 60 and i >= 60 and side[i] != 0: return i, int(side[i]), i + 30
            run = 0
    return None


def trend_day(g, x):
    h = g['high'][:150].max(); l = g['low'][:150].min(); c = g['close'][149]
    if h - l < .7 * x['atr']: return None
    p = (c - l) / (h - l)
    if p > .85: return 149, 1, 389
    if p < .15: return 149, -1, 389
    return None


def vol_spike(g):
    v = g['volume']; c = g['close']; o = g['open']
    for i in range(20, 360):
        if v[i] > 4 * v[i - 20:i].mean() and c[i] != o[i]: return i, int(np.sign(c[i] - o[i])), i + 15
    return None


def block(d):
    return 'DEV' if d.year <= 2022 else ('VAL' if d.year <= 2025 else 'F26')


rows = []
prev = None; ranges = []
for d in days:
    g = A[d]
    if len(g['close']) < N: prev = g; ranges.append(g['high'].max() - g['low'].min()); continue
    if prev is not None and len(ranges) >= 20:
        pc = prev['close'][-1]
        x = dict(atr=np.mean(ranges[-20:]), pc=pc, ph=prev['high'].max(), pl=prev['low'].min(),
                 guard=abs(g['open'][0] / pc - 1) > .015)
        for name, fn in RULES.items():
            r = fn(g, x)
            if r is None or r[1] == 0: continue
            i, dr, j, cs = r
            gross = dr * (g['close'][j] - g['close'][i])
            rows.append(dict(rule=name, day=d, blk=block(d), gross_traded=gross, cont_gross=gross * cs, dir=dr))
        for b in range(13):
            s, e = b * 30, min(b * 30 + 30, 390) - 1
            ref = g['open'][0] if b == 0 else g['close'][s - 1]
            rows.append(dict(rule=f'TOD {9 + (30 + b * 30) // 60 - 1 + (1 if (30 + b*30) % 60 == 0 and False else 0)}', day=d, blk=block(d),
                             gross_traded=g['close'][e] - ref, cont_gross=g['close'][e] - ref, dir=1, tod=b))
    prev = g; ranges.append(g['high'].max() - g['low'].min())

T = pd.DataFrame(rows)
T.loc[T.tod.notna(), 'rule'] = T.loc[T.tod.notna(), 'tod'].map(lambda b: f"TOD long {pd.Timestamp('2020-01-01 09:30') + pd.Timedelta(minutes=30*int(b)):%H:%M}")


def summarize(fam):
    out = []
    for name, s in T[T.rule.isin(fam)].groupby('rule', sort=False):
        r = {'rule': name}
        for b in ['DEV', 'VAL', 'F26']:
            x = s[s.blk == b].cont_gross
            r[f'{b}_n'] = len(x); r[f'{b}_cont'] = x.mean() if len(x) else np.nan
            r[f'{b}_p'] = stats.ttest_1samp(x, 0).pvalue if len(x) > 2 else np.nan
        pooled = s[s.blk.isin(['DEV', 'VAL'])].cont_gross
        r['pool_p'] = stats.ttest_1samp(pooled, 0).pvalue
        side = np.sign(pooled.mean())  # trade continuation if positive, fade if negative
        for b in ['DEV', 'VAL', 'F26']:
            x = side * s[s.blk == b].cont_gross - COST
            r[f'{b}_net'] = x.mean() if len(x) else np.nan
            r[f'{b}_win'] = (x > 0).mean() if len(x) else np.nan
        r['side'] = 'cont' if side > 0 else 'fade'
        r['SURVIVES'] = bool(np.sign(r['DEV_cont']) == np.sign(r['VAL_cont']) and r['DEV_p'] < .05 and r['VAL_p'] < .05
                             and r['DEV_net'] > 0 and r['VAL_net'] > 0)
        out.append(r)
    o = pd.DataFrame(out)
    m = len(o); order = o.pool_p.argsort().to_numpy(); holm = np.empty(m); run = 0
    for rank, idx in enumerate(order):
        run = max(run, min(1, (m - rank) * o.pool_p.iloc[idx])); holm[idx] = run
    o['holm'] = holm
    return o


pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)
cols = ['rule', 'side', 'DEV_n', 'DEV_cont', 'DEV_p', 'VAL_n', 'VAL_cont', 'VAL_p', 'DEV_net', 'VAL_net', 'DEV_win', 'VAL_win', 'F26_n', 'F26_net', 'holm', 'SURVIVES']
S = summarize(list(RULES)); Q = summarize(sorted(T[T.tod.notna()].rule.unique()))
for name, o in [('SETUP RULES', S), ('TIME-OF-DAY DRIFT (long, gross)', Q)]:
    print('\n==', name); print(o[cols].round(3).to_string(index=False))
S.to_csv('reports/intraday_setup_matrix_rules.csv', index=False); Q.to_csv('reports/intraday_setup_matrix_tod.csv', index=False)
T.to_csv('reports/intraday_setup_matrix_trades.csv', index=False)
print('\nsessions:', T.day.nunique(), ' survivors:', int(S.SURVIVES.sum()), '+', int(Q.SURVIVES.sum()))
