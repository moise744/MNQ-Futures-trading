"""v23.132 per reports/PREREG_ODM1_TRADE_MANAGEMENT_V23_132.md. Frozen ODM1 entries; 12 management variants; select on era A by per-trade
Sharpe, validate once on era B. Shorts are mirrored into long space (prices negated), so every rule is written once."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from exit_methods_small_account import load, entries
E0, END = 5, 389
VARS = ['V0', 'V1', 'V2', 'V3', 'V4', 'V5', 'V6', 'V7', 'V8', 'V9', 'V10', 'V11']


def simulate(t, v):
    o, h, l, c = t['a']; d = t['dir']; ep = o[E0]
    O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
    R = 0.25 * t['adr'] / 1e4 * ep; e0 = O[E0]
    if v == 'V0': return [(e0, C[END], 1.0)]
    k = {'V2': 1.0, 'V3': 1.5, 'V4': 2.0}.get(v, 1.0)
    stop = e0 - k * R; best = e0; units = [[e0, 1.0]]; adds = 0; pending = None; half = False; closed = []
    for i in range(E0, END + 1):
        if pending is not None:                                    # pyramid add decided at the prior close, filled at this open
            units.append([O[i], 1.0]); stop = max(stop, pending); pending = None
        if L[i] <= stop:                                           # stop first (conservative); gap-through fills at the open
            fill = min(O[i], stop); return closed + [(u[0], fill, u[1]) for u in units]
        if v == 'V10' and not half and H[i] > e0 + 1.5 * R:        # partial: half off at +1.5R (target must trade through)
            closed.append((e0, e0 + 1.5 * R, 0.5)); units[0][1] = 0.5; half = True
        best = max(best, C[i]); p = (best - e0) / R; mins = i - E0
        if v in ('V2', 'V3', 'V4'): stop = max(stop, best - k * R)
        elif v == 'V5':
            if p >= 1: stop = max(stop, e0)
            if p >= 2: stop = max(stop, best - R)
        elif v == 'V6':
            n = int(np.floor(p))
            if n >= 1: stop = max(stop, e0 + (n - 1) * R)
        elif v == 'V7':
            if mins >= 60 and C[i] > e0: stop = max(stop, e0)
            if mins >= 120: stop = max(stop, best - 0.5 * R)
        elif v == 'V8':
            if p >= 1: stop = max(stop, L[max(E0, i - 29):i + 1].min())
        elif v == 'V9': stop = max(stop, best - R * max(0.4, 1 - 0.15 * p))
        elif v == 'V10':
            if half: stop = max(stop, e0, best - R)
        elif v == 'V11':
            if adds == 0 and C[i] >= e0 + R and i < END: pending = e0; adds = 1
            elif adds == 1 and C[i] >= e0 + 2 * R and i < END: pending = e0 + R; adds = 2
            if adds == 2 and pending is None: stop = max(stop, best - R)
    return closed + [(u[0], C[END], u[1]) for u in units]


def run(T):
    rows = []
    for t in T:
        ep = t['a'][0][E0]; Rbp = 0.25 * t['adr']
        cu = 0.942 if t['era'] == 'A' else 1.5 / ep * 1e4
        for v in VARS:
            legs = simulate(t, v)
            g = sum(w * (x - e) / ep * 1e4 for e, x, w in legs); units = sum(w for _, _, w in legs if True)
            units = 1.0 if v == 'V10' else units                   # the partial splits one unit
            rows.append(dict(day=t['day'], era=t['era'], v=v, net=g - cu * units, R=Rbp, units=units))
    return pd.DataFrame(rows)


def stats_(x, Rv):
    w, ls = x[x > 0], x[x <= 0]; eq = np.cumsum(x); m = s = 0
    for z in x: m = m + 1 if z <= 0 else 0; s = max(s, m)
    return dict(n=len(x), mean=x.mean(), sharpe=x.mean() / x.std(), win=(x > 0).mean(), avgW_R=(w / Rv[x > 0]).mean(), avgL_R=(ls / Rv[x <= 0]).mean(),
                exp_R=(x / Rv).mean(), worst=x.min(), maxDD=(eq - np.maximum.accumulate(eq)).min(), streak=s)


if __name__ == '__main__':
    A, B = load(); TA = [t for t in entries(A, 'A') if len(np.unique(t['a'][3])) >= 50]; TB = entries(B, 'B')
    D = pd.concat([run(TA), run(TB)])
    print(f"trades A {len(TA)} B {len(TB)} | boundary: V0 two-era mean {D[D.v == 'V0'].net.mean():+.2f} bp (ODM1 +8.75); V1 A {D[(D.v == 'V1') & (D.era == 'A')].net.mean():+.2f} / B {D[(D.v == 'V1') & (D.era == 'B')].net.mean():+.2f} (v23.115 'C s0.25 stop only' +5.41 / +5.06)")
    out = []
    for v in VARS:
        for era in ('A', 'B'):
            g = D[(D.v == v) & (D.era == era)]; out.append(dict(v=v, era=era, **stats_(g.net.values, g.R.values)))
    S = pd.DataFrame(out); pd.set_option('display.width', 250)
    print(S.round(3).to_string(index=False))
    SA = S[S.era == 'A'].set_index('v'); top = SA.sharpe.idxmax(); print(f"\nSELECTED on era A by Sharpe: {top} (A Sharpe {SA.sharpe[top]:.3f} vs V0 {SA.sharpe['V0']:.3f})")
    b0 = D[(D.v == 'V0') & (D.era == 'B')].net.values; b1 = D[(D.v == top) & (D.era == 'B')].net.values
    rng = np.random.default_rng(132); n = len(b0); diffs = []
    for _ in range(2000):
        i = rng.integers(0, n, n); diffs.append(b1[i].mean() / b1[i].std() - b0[i].mean() / b0[i].std())
    p = np.mean(np.array(diffs) <= 0)
    print(f"VALIDATION era B: {top} Sharpe {b1.mean() / b1.std():.3f} vs V0 {b0.mean() / b0.std():.3f} | mean {b1.mean():+.2f} vs {b0.mean():+.2f} bp | bootstrap p {p:.3f} -> PASS {bool(p < .05 and b1.mean() > 0)}")
    D.to_csv('reports/odm1_trade_management_trades.csv', index=False)
