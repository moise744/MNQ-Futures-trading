"""v24.41 per reports/PREREG_ODM1T_FED_BLACKOUT_V24_41.md."""
import pickle, sys
from pathlib import Path
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from scipy import stats
from odm1t_levers import sim, net_bp
from odm1t_mid_tier import tiers
from engine.ml import data
from two_era_rule_library import to_sessions

FX = Path('../FX-Majors-trading').resolve()
S = dict(data.sessions()['B'])
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
S.update(to_sessions(pd.concat([g for k, g in D.items() if k.year == 2026]).sort_index(), ['open', 'high', 'low', 'close']))
T = pd.DataFrame([dict(day=pd.Timestamp(t['day']), R=net_bp(t, sim(t)) / (0.25 * t['adr'])) for t in tiers(S, 'B') if t['tier'] == 'TOP'])
T['y'] = T.day.dt.year
assert abs(T[T.y <= 2025].R.mean() - 0.1355) < 5e-4
cb = pd.read_parquet(FX / 'data/items/cb_decisions.parquet'); cb['fk'] = pd.to_datetime(cb.first_known, utc=True)
fomc = sorted({pd.Timestamp(t.tz_convert('America/New_York').date()) for t in cb[cb.source == 'FOMC decision'].fk})
print(f"FOMC decisions loaded: {len(fomc)} ({fomc[0]:%Y-%m-%d} .. {fomc[-1]:%Y-%m-%d})")
black, excl = set(), set()
for f in fomc:
    sat = f - pd.Timedelta(days=(f.dayofweek - 5) % 7 or 7)            # the Saturday before the decision
    start = sat - pd.Timedelta(days=7)                                    # the second Saturday before
    for d in pd.date_range(start, f - pd.Timedelta(days=1)): black.add(d)
    excl.update({f, f + pd.Timedelta(days=1)})
T['grp'] = np.where(T.day.isin(excl), 'excl', np.where(T.day.isin(black), 'BLACKOUT', 'OTHER'))
sp = pd.concat([pd.read_parquet(FX / f'data/text/fed_speeches/{f}.parquet') for f in ('index', 'index_2021_2023', 'index_2024_2025')])
sp = sp[sp.ok]; sd = pd.to_datetime(sp.first_known, utc=True).dt.tz_convert('America/New_York').dt.normalize().dt.tz_localize(None)
bd = pd.bdate_range('2020-01-01', '2025-12-31'); inb = bd.isin(list(black)); ine = bd.isin(list(excl))
cnt = sd.value_counts().reindex(bd, fill_value=0)
print(f"sanity: Fed speeches per business day, blackout {cnt[inb & ~ine].mean():.3f} vs other {cnt[~inb & ~ine].mean():.3f}")
H = T[T.y <= 2025]; b, o = H[H.grp == 'BLACKOUT'].R, H[H.grp == 'OTHER'].R
p = stats.ttest_ind(b, o, equal_var=False, alternative='greater').pvalue
h1 = H[H.y <= 2022]; h2 = H[H.y >= 2023]
d1 = h1[h1.grp == 'BLACKOUT'].R.mean() - h1[h1.grp == 'OTHER'].R.mean(); d2 = h2[h2.grp == 'BLACKOUT'].R.mean() - h2[h2.grp == 'OTHER'].R.mean()
print(f"counts {H.grp.value_counts().to_dict()}")
print(f"T1: BLACKOUT {b.mean():+.3f} R (n {len(b)}) vs OTHER {o.mean():+.3f} (n {len(o)}); one-sided p {p:.4f}; halves diff {d1:+.3f} / {d2:+.3f} -> {'PASS' if p < .05 and d1 > 0 and d2 > 0 else 'FAIL'}")
print("by year BLACKOUT:", H[H.grp == 'BLACKOUT'].groupby('y').R.mean().round(3).to_dict())
print("by year OTHER   :", H[H.grp == 'OTHER'].groupby('y').R.mean().round(3).to_dict())
yrs = 5.5
print(f"R/yr all {H.R.sum()/yrs:.1f} | blackout only {b.sum()/yrs:.1f} | skip blackout {(H.R.sum()-b.sum())/yrs:.1f} | $ at $15: blackout-only {b.sum()*15/yrs:+.0f}/yr")
F = T[T.y == 2026]; print("2026 Jan-May:", F.groupby('grp').R.agg(['count', 'mean']).round(3).to_dict())
