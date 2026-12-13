"""v24.39 (owner 2026-11-28: "always wake up, look for the MNQ setup every day, risk small, aim to gain more, always do it on ODM1-T").
Descriptive engineering, frozen rules, Databento MNQ 2020-07 -> 2025-12 (+ Jan-May 2026 shown separately).
Plans: A = ODM1-T as frozen (TOP days only); B = every day, in the opening move's direction, ODM1-T stop/trail;
C/D = the same two with the v24.37 data-preferred stop (0.15 x ADR20, no trail, hold to 15:59).
Fixed dollar risk per trade ($15), so $ = R x 15. LOW/MID tier results were already printed before (v23.194), so this is not a test."""
import pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from odm1t_levers import sim, net_bp, E0, END
from engine.ml import data
from two_era_rule_library import to_sessions


def k15(t):
    o, h, l, c = t['a']; d = t['dir']
    O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
    R = 0.15 * t['adr'] / 1e4 * o[E0]; e0 = O[E0]; stop = e0 - R
    for i in range(E0, END + 1):
        if L[i] <= stop: return [(e0, min(O[i], stop))]
    return [(e0, C[END])]


S = dict(data.sessions()['B'])
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
S.update(to_sessions(pd.concat([g for k, g in D.items() if k.year == 2026]).sort_index(), ['open', 'high', 'low', 'close']))
days = sorted(S); ms, rng = [], []
for d in days:
    o, h, l, c = S[d]; ms.append((c[4] / o[0] - 1) * 1e4); rng.append((h.max() - l.min()) / o[0] * 1e4)
am = pd.Series(np.abs(ms)); lo = am.shift(1).rolling(250, min_periods=120).quantile(1 / 3).values
hi = am.shift(1).rolling(250, min_periods=120).quantile(2 / 3).values; adr = pd.Series(rng).shift(1).rolling(20, min_periods=20).median().values
rows = []
for d, m, a, b, r in zip(days, ms, lo, hi, adr):
    if np.isnan(r) or np.isnan(a) or m == 0: continue
    t = dict(a=S[d], dir=np.sign(m), adr=r, era='B')
    rows.append(dict(day=pd.Timestamp(d), tier='TOP' if abs(m) > b else ('MID' if abs(m) > a else 'LOW'),
                     RT=net_bp(t, sim(t)) / (0.25 * r), RK=net_bp(t, k15(t)) / (0.15 * r)))
X = pd.DataFrame(rows); X['y'] = X.day.dt.year
H = X[X.y <= 2025]; assert abs(H[H.tier == 'TOP'].RT.mean() - 0.1355) < 5e-4
print(f"sessions {len(H)} (2020-07..2025); tiers {H.tier.value_counts().to_dict()}; boundary ODM1-T TOP {H[H.tier=='TOP'].RT.mean():+.4f} R")
print("mean R by tier (ODM1-T stop / tight 0.15 stop):", H.groupby('tier')[['RT', 'RK']].mean().round(3).to_dict())
yrs = (H.day.max() - H.day.min()).days / 365.25
for name, sel, col in (("A  ODM1-T, big-move days only", H.tier == 'TOP', 'RT'), ("B  every day, ODM1-T stop", H.tier.notna(), 'RT'),
                       ("C  big-move days, tight stop", H.tier == 'TOP', 'RK'), ("D  every day, tight stop", H.tier.notna(), 'RK')):
    s = H[sel].set_index('day')[col]; usd = s * 15; eq = usd.cumsum(); dd = (eq - eq.cummax()).min()
    r_ = (s <= 0).astype(int); lr = r_.groupby((r_ == 0).cumsum()).sum().max()
    mo = usd.groupby(usd.index.to_period('M')).sum(); yr = usd.groupby(usd.index.year).sum()
    F = X[X.y == 2026]; f = (F[F.tier == 'TOP'] if 'big' in name else F)[col]
    print(f"\n{name}: {len(s)} trades ({len(s)/yrs:.0f}/yr), {s.mean():+.3f} R/trade, win {(s>0).mean():.0%}, best {s.max():+.1f} R")
    print(f"   at $15 risk: total ${usd.sum():+,.0f} (${usd.sum()/yrs:+,.0f}/yr), max drawdown ${dd:,.0f}, longest losing run {lr}, "
          f"winning months {(mo>0).mean():.0%} of {len(mo)}, worst month ${mo.min():+,.0f}")
    print(f"   by year: {yr.round(0).astype(int).to_dict()} | 2026 Jan-May: {len(f)} trades {f.mean():+.3f} R (${f.sum()*15:+,.0f})")
