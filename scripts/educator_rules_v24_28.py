"""v24.28 per reports/PREREG_EDUCATOR_RULES_V24_28.md: the 'five commandments' rules on Databento MNQ 2020-25 (+ Jan-May 2026 descriptive)."""
import pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from scipy import stats
from odm1t_levers import entries, sim, E0, END
from engine.ml import data
from two_era_rule_library import to_sessions

TICK, COST = 0.25, 1.5
S = dict(data.sessions()['B'])
D6 = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
S.update(to_sessions(pd.concat([g for k, g in D6.items() if k.year == 2026]).sort_index(), ['open', 'high', 'low', 'close']))
half = lambda d: '2020-22' if d.year <= 2022 else ('2023-25' if d.year <= 2025 else '2026')


def mirror(t):
    o, h, l, c = t['a']
    return ((o, h, l, c) if t['dir'] > 0 else (-o, -l, -h, -c)), 0.25 * t['adr'] / 1e4 * t['a'][0][E0]


def ladder(t):
    (O, H, L, C), R = mirror(t); e0 = O[E0]; stop = e0 - R; rem = 1.0; pnl = 0.0; stage = 0
    for i in range(E0, END + 1):
        if O[i] <= stop: return (pnl + rem * (O[i] - e0) - COST) / R
        if L[i] <= stop: return (pnl + rem * (stop - e0) - COST) / R
        if stage == 0 and H[i] > e0 + R: pnl += 0.5 * R; rem = 0.5; stop = e0; stage = 1
        if stage == 1 and H[i] > e0 + 2 * R: pnl += 0.25 * 2 * R; rem = 0.25; stop = e0 + R; stage = 2
    return (pnl + rem * (C[END] - e0) - COST) / R


def pct_stop(t):
    (O, H, L, C), R = mirror(t); e0 = O[E0]; stop = e0 - 0.01 * abs(e0)
    for i in range(E0, END + 1):
        if O[i] <= stop: return (O[i] - e0 - COST) / R
        if L[i] <= stop: return (stop - e0 - COST) / R
    return (C[END] - e0 - COST) / R


def odm1t(t):
    (O, H, L, C), R = mirror(t); x = sim(t)[0]
    return (x[1] - x[0] - COST) / R


# ---- boundary: hand-built long day that runs +3R then falls back to entry ----
o = np.full(390, 100.0); c = o.copy(); h = o + 0.1; l = o - 0.1
c[5:40] = np.linspace(100, 103, 35); c[40:] = np.linspace(103, 100.2, 350); o[1:] = c[:-1]; h = np.maximum(o, c) + 0.05; l = np.minimum(o, c) - 0.05
tb = dict(a=(o, h, l, c), dir=1, adr=400.0)                 # R = 0.25*400bp*o[5] = 1% of 100 = 1.0 point
o5 = o[E0]; Rb = 0.01 * o5
exp = (0.5 * Rb + 0.25 * 2 * Rb + 0.25 * (Rb) - COST) / Rb     # half at +1R, quarter at +2R, last quarter stopped at +1R
assert abs(ladder(tb) - exp) < 1e-9, (ladder(tb), exp)
print(f'boundary OK: ladder on a hand-built +3R-then-fade day = {ladder(tb):+.3f}R (hand: {exp:+.3f}R)')

# ---- C1 / C2 ----
T, _ = entries(S, 'B')
X = pd.DataFrame([dict(day=pd.Timestamp(t['day']), base=odm1t(t), ladder=ladder(t), pct=pct_stop(t)) for t in T]); X['h'] = X.day.map(half)
print(f'\nC1/C2 on {len(X)} ODM1 trades (base = ODM1-T, the 1R trailing stop):')
for col, lab in (('base', 'ODM1-T now'), ('ladder', 'C1 his scale-out ladder'), ('pct', 'C2 1%-of-price stop, hold')):
    g = X.groupby('h')[col]; sh = g.mean() / g.std()
    print(f"  {lab:28s} mean R {g.mean().round(3).to_dict()} | Sharpe {sh.round(3).to_dict()} | win {(X[col] > 0).mean():.0%} | worst {X[col].min():+.2f}R best {X[col].max():+.2f}R")

# ---- C3 daily rules on a many-trades-a-day scalp engine (copied from v23.203, LAST parameterised) ----
def scalps(a, d, last, W=5, T_MAX=15):
    o, h, l, c = a; O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c); out = []; i = W + 4
    while i < last:
        if C[i] > H[i - W:i].max():
            e = O[i + 1]; stop = L[i - W + 1:i + 1].min() - TICK; r = e - stop
            if r > TICK:
                tgt = e + 2 * r; x = None; j = i + 1
                while j <= min(i + T_MAX, len(C) - 1):
                    if L[j] <= stop: x = min(O[j], stop); break
                    if H[j] >= tgt: x = max(O[j], tgt); break
                    j += 1
                if x is None: j = min(i + T_MAX, len(C) - 1); x = C[j]
                out.append((x - e - COST) / r); i = j + 1; continue
        i += 1
    return out


days = [d for d in sorted(S) if pd.Timestamp(d).year <= 2025]
per_day = {}
for d in days:
    o, h, l, c = S[d]; m = c[4] / o[0] - 1
    if m != 0: per_day[pd.Timestamp(d)] = scalps(S[d], np.sign(m), last=330)


def apply(trades, rule):
    pnl, peak, losses, taken = 0.0, 0.0, 0, []
    for r in trades:
        if rule in ('G', 'G+L3') and pnl >= 4: break
        if rule in ('L3', 'G+L3') and losses >= 3: break
        if rule == 'GB' and peak >= 4 and pnl <= 0.8 * peak: break
        taken.append(r); pnl += r; peak = max(peak, pnl); losses += r < 0
    return taken


print(f"\nC3 daily rules: breakout scalps on every RTH day 2020-25 ({len(per_day)} days, {sum(len(v) for v in per_day.values())} scalps, {np.mean([len(v) for v in per_day.values()]):.1f} a day)")
for rule in ('none', 'G', 'L3', 'GB', 'G+L3'):
    rows = [(d, apply(v, rule)) for d, v in per_day.items()]
    dayR = pd.Series({d: sum(t) for d, t in rows}); trades = np.concatenate([t for _, t in rows if t])
    hh = dayR.groupby(dayR.index.map(half)).mean().round(3).to_dict()
    print(f"  {rule:5s}: per day {dayR.mean():+.3f}R (halves {hh}) | losing days {(dayR < 0).mean():.0%} | worst day {dayR.min():+.1f}R | best day {dayR.max():+.1f}R | "
          f"trades/day {len(trades) / len(dayR):.1f} | per trade {trades.mean():+.3f}R")
prev_loss, prev_win = [], []
for v in per_day.values():
    for a_, b_ in zip(v[:-1], v[1:]): (prev_loss if a_ < 0 else prev_win).append(b_ > 0)
print(f"  serial dependence: win rate after a loss {np.mean(prev_loss):.1%} (n {len(prev_loss)}) vs after a win {np.mean(prev_win):.1%} (n {len(prev_win)}); "
      f"chi-square p {stats.chi2_contingency([[sum(prev_loss), len(prev_loss) - sum(prev_loss)], [sum(prev_win), len(prev_win) - sum(prev_win)]])[1]:.3f}")

# ---- C4 reversal swing trade ----
dd = sorted(S); cl = pd.Series({pd.Timestamp(d): S[d][3][-1] for d in dd}); op = pd.Series({pd.Timestamp(d): S[d][0][0] for d in dd})
hi = pd.Series({pd.Timestamp(d): S[d][1].max() for d in dd}); lo = pd.Series({pd.Timestamp(d): S[d][2].min() for d in dd})
adr = ((hi - lo) / op * 1e4).shift(1).rolling(20).median()
def rsi(x, n):
    dlt = x.diff(); up = dlt.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean(); dn = (-dlt.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + up / dn)
ret = cl.diff(); idx = cl.index
for n in (14, 2):
    R_ = rsi(cl, n); out = []; free = 0                          # fix 1: one open trade at a time (bets, section 14)
    for k in range(25, len(idx) - 4):
        if k < free: continue
        last3 = ret.iloc[k - 2:k + 1]
        side = -1 if ((last3 > 0).all() and R_.iloc[k] > 80) else (1 if ((last3 < 0).all() and R_.iloc[k] < 20) else 0)
        if side == 0 or idx[k + 3].year != idx[k + 1].year: continue
        e = op.iloc[k + 1]; stopd = adr.iloc[k] / 1e4 * e; x = None
        for j in range(k + 1, k + 4):
            sp = e - side * stopd
            if j > k + 1 and side * (op.iloc[j] - sp) <= 0: x = op.iloc[j]; break      # fix 2: gap through the stop fills at the open
            bad = lo.iloc[j] <= sp if side > 0 else hi.iloc[j] >= sp
            if bad: x = sp; break
        if x is None: x = cl.iloc[k + 3]
        free = j + 1 if x is not None and j < k + 3 else k + 4
        out.append(dict(day=idx[k], side=side, net=side * (x - e) - COST, bp=(side * (x - e) - COST) / e * 1e4))
    Q = pd.DataFrame(out)
    if len(Q) == 0: print(f'\nC4 RSI({n}): no signals'); continue
    Q['h'] = Q.day.map(half); M = Q[Q.h != '2026']; t_ = stats.ttest_1samp(M.bp, 0)
    p = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
    print(f"\nC4 reversal swing RSI({n}): {len(M)} trades 2020-25 ({M.side.value_counts().to_dict()}) | mean {M.bp.mean():+.1f} bp, ${2 * M.net.mean():+.1f} per micro | "
          f"win {(M.bp > 0).mean():.0%} | one-sided p {p:.3f} | halves {M.groupby('h').bp.mean().round(1).to_dict()} | 2026: {Q[Q.h == '2026'].bp.round(1).tolist()}")
