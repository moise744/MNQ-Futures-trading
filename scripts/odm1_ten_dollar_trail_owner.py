"""Owner question 2026-11-21 (descriptive, not a new test): ODM1 entries with a $10 (5-point, 1 micro) initial stop that trails 5 points
behind the best close, exit at 15:59 at the latest. Stop-first inside a bar. Cost 1.5 pt round trip ($3). Databento MNQ 2020-2025.
Compared with the same exit on random-direction entries (same days) and with frozen ODM1-T."""
import pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from odm1t_levers import sim, net_bp, E0, END
from odm1t_mid_tier import tiers
from engine.ml import data

S = dict(data.sessions()['B'])
rng = np.random.default_rng(7)


def trail_pts(t, stop_pts, d=None):
    o, h, l, c = t['a']; d = t['dir'] if d is None else d
    O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
    e0 = O[E0]; stop = e0 - stop_pts; best = e0
    for i in range(E0, END + 1):
        if L[i] <= stop:
            return min(O[i], stop) - e0
        best = max(best, C[i]); stop = max(stop, best - stop_pts)
    return C[END] - e0


rows = []
for t in tiers(S, 'B'):
    if t['tier'] != 'TOP':
        continue
    day = pd.Timestamp(t['day'])
    if day.year > 2025:
        continue
    p = trail_pts(t, 5.0) - 1.5
    q = trail_pts(t, 5.0, d=rng.choice([-1, 1])) - 1.5
    ref = net_bp(t, sim(t)) / 1e4 * t['a'][0][E0]       # frozen ODM1-T in points (approx, bp of entry)
    rows.append(dict(day=day, y=day.year, pts=p, rand=q, odm1t=ref))
X = pd.DataFrame(rows)
assert len(X) == 444
usd = X.pts * 2
print(f"$10-stop + $10 trail, 1 micro, 444 trades 2020-2025:")
print(f"  total ${usd.sum():+,.0f}  | per trade ${usd.mean():+.2f} | win {(X.pts>0).mean():.0%} | avg win ${usd[usd>0].mean():+.2f} | avg loss ${usd[usd<0].mean():+.2f} | best ${usd.max():+.0f}")
eq = usd.cumsum(); print(f"  max drawdown ${(eq-eq.cummax()).min():+,.0f} | longest losing streak {max(len(list(g)) for k,g in __import__('itertools').groupby(usd<0) if k)}")
print(f"  by year: {(usd.groupby(X.y).sum()).round(0).to_dict()}")
print(f"  same exit, RANDOM direction (same days): per trade ${X.rand.mean()*2:+.2f}, total ${X.rand.sum()*2:+,.0f}")
print(f"  frozen ODM1-T (1R trail, about 50-80 pt stop), same trades: per trade ${X.odm1t.mean()*2:+.2f}, total ${X.odm1t.sum()*2:+,.0f}")
