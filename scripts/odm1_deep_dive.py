"""v23.107 ODM1 deep dive per reports/PREREG_ODM1_DEEP_DIVE_V23_107.md (rule frozen; descriptive)."""
import pickle, sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load

A, B = load()
mi = lambda hh, mm: (hh - 9) * 60 + mm - 30
CK = {'10:00': mi(9, 59), '10:30': mi(10, 29), '11:00': mi(10, 59), '12:00': mi(11, 59), '13:00': mi(12, 59), '14:00': mi(13, 59),
      '15:00': mi(14, 59), '15:59': 389}
# era B volume (RTH cache has volume)
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
vol5 = {pd.Timestamp(k): g.volume.iloc[:5].sum() for k, g in D.items() if 2020 <= k.year <= 2025 and len(g) >= 380}


def trades(S, era):
    rows = []; ms = []
    for d in sorted(S):
        o, h, l, c = S[d]
        M = (c[4] / o[0] - 1) * 1e4; ms.append(M); rows.append((d, o, h, l, c, M))
    cut = pd.Series(np.abs(ms)).shift(1).rolling(250, min_periods=120).quantile(2 / 3).values
    out = []
    for (d, o, h, l, c, M), q in zip(rows, cut):
        if not (abs(M) > q): continue
        out.append(dict(day=d, era=era, o=o, h=h, l=l, c=c, M=M, dir=np.sign(M)))
    return out


T = trades(A, 'A') + trades(B, 'B')
cost_pts = lambda era, ep: (0.942 / 1e4 * ep) if era == 'A' else 1.5
print(f"ODM1 trades: era A {sum(t['era'] == 'A' for t in T)}, era B {sum(t['era'] == 'B' for t in T)}")

# A1 profit timing (bp, gross of costs, entry 09:35 open)
print('\nA1 cumulative gross bp along the day (entry 09:35):')
for era in ('A', 'B'):
    Te = [t for t in T if t['era'] == era]
    cum = {k: np.mean([t['dir'] * (t['c'][i] / t['o'][5] - 1) * 1e4 for t in Te]) for k, i in CK.items()}
    fin = cum['15:59']
    print(f"   era {era}: " + ' | '.join(f"{k} {v:+.1f} ({v / fin:.0%})" for k, v in cum.items()))

# A2 entry delay (net bp, exit 15:59)
print('\nA2 entry-delay curve (net bp, exit 15:59):')
for lab, ei in (('09:35', 5), ('09:36', 6), ('09:37', 7), ('09:40', 10), ('09:45', 15), ('10:00', 30), ('10:30', 60)):
    vals = {era: np.mean([t['dir'] * (t['c'][389] / t['o'][ei] - 1) * 1e4 - (0.942 if era == 'A' else 1.5 / t['o'][ei] * 1e4) for t in T if t['era'] == era]) for era in ('A', 'B')}
    print(f"   entry {lab}: era A {vals['A']:+.2f} | era B {vals['B']:+.2f}")


# A3 exits (era B points; era A bp)
def exit_variant(t, kind):
    o, h, l, c, d = t['o'], t['h'], t['l'], t['c'], t['dir']; ep = o[5]; R = h[:5].max() - l[:5].min()
    if kind.startswith('time'):
        x = {'time12': CK['12:00'], 'time13': CK['13:00'], 'time14': CK['14:00'], 'time15': CK['15:00'], 'time1559': 389}[kind]
        return d * (c[x] - ep)
    best = 0.0; stop = None
    for i in range(5, 390):
        fav = d * ((h[i] if d > 0 else l[i]) - ep); adv = d * ((l[i] if d > 0 else h[i]) - ep)
        if stop is not None and adv <= stop:
            op = d * (o[i] - ep); return min(op, stop) if op < stop else stop
        if kind == 'target' and fav >= 2 * R: return 2 * R
        best = max(best, fav)
        if kind == 'breakeven' and best >= R: stop = 0.0
        if kind == 'trail' and best >= R: stop = max(stop if stop is not None else -1e9, best - R)
    return d * (c[389] - ep)


print('\nA3 exits (era B net points / era A net bp):')
for kind in ('time12', 'time13', 'time14', 'time15', 'time1559', 'breakeven', 'trail', 'target'):
    b = [exit_variant(t, kind) - 1.5 for t in T if t['era'] == 'B']
    a = [exit_variant(t, kind) / t['o'][5] * 1e4 - 0.942 for t in T if t['era'] == 'A']
    print(f"   {kind:9s}: era B {np.mean(b):+.2f} pt (win {np.mean(np.array(b) > 0):.0%}) | era A {np.mean(a):+.2f} bp")

# A4 opening volume (era B)
TB = [t for t in T if t['era'] == 'B']
vs = pd.Series(vol5).sort_index(); rel = vs / vs.shift(1).rolling(20).mean()
rows = []
for t in TB:
    r = rel.get(t['day'], np.nan)
    rows.append(dict(rel=r, pts=t['dir'] * (t['c'][389] - t['o'][5]) - 1.5))
V = pd.DataFrame(rows).dropna(); V['vq'] = pd.qcut(V.rel, 3, labels=['low', 'mid', 'high'])
print('\nA4 opening-volume tercile (era B, net pts):', V.groupby('vq', observed=True).pts.agg(['mean', 'count']).round(2).to_dict())

# A5 shape
rows = []
for t in T:
    o, h, l, c, d = t['o'], t['h'], t['l'], t['c'], t['dir']
    hi5, lo5 = h[:5].max(), l[:5].min(); rng5 = hi5 - lo5
    loc = ((c[4] - lo5) / rng5) if d > 0 else ((hi5 - c[4]) / rng5)
    net = d * (c[389] / o[5] - 1) * 1e4 - (0.942 if t['era'] == 'A' else 1.5 / o[5] * 1e4)
    rows.append(dict(era=t['era'], loc=loc, net=net))
Sh = pd.DataFrame(rows); Sh['lq'] = pd.cut(Sh['loc'], [-0.01, 1 / 3, 2 / 3, 1.01], labels=['weak close', 'mid', 'strong close'])
print('\nA5 close location in the 5-min range, along the signal (net bp):')
print(Sh.groupby(['lq', 'era'], observed=True).net.agg(['mean', 'count']).round(2).unstack().to_string())

# A6 streaks and drawdowns (era B, 1 micro)
usd = pd.Series([(t['dir'] * (t['c'][389] - t['o'][5]) - 1.5) * 2 for t in TB], index=[t['day'] for t in TB])
loss = (usd < 0).astype(int); streak = (loss.groupby((loss != loss.shift()).cumsum()).cumsum() * loss).max()
eq = usd.cumsum(); dd = eq - eq.cummax(); under = (dd < 0).astype(int)
dur = (under.groupby((under != under.shift()).cumsum()).cumsum() * under).max()
w20 = usd.rolling(20).sum().min()
print(f"\nA6 era B 1 micro: trades {len(usd)}, longest losing streak {streak}, longest time under water {dur} trades, worst 20-trade window ${w20:.0f}, max DD ${dd.min():.0f}")

# A7 small account: Nasdaq-100 CFD at $0.10 per point (MNQ micro = $2/pt -> scale 0.05)
s = 0.10 / 2.0; small = usd * s
eqs = small.cumsum(); dds = (eqs - eqs.cummax()).min()
print(f"A7 CFD at $0.10/pt: ${small.mean():+.2f}/trade, ${small.sum() / 1490:+.2f}/trading day, worst trade ${small.min():.0f}, max DD ${dds:.0f}, "
      f"account for DD <= 20%: ${-dds / .2:,.0f} (note: CFD spread/financing differ from MNQ; check broker)")
