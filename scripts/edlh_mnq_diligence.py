"""EDLH-EXP diligence on MNQ 2020-2025 (descriptive; rule unchanged): points, MAE/MFE, entry-time sensitivity, frequency."""
import pickle
import numpy as np, pandas as pd
NY = 'America/New_York'
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); keys = sorted(k for k in D if 2019 <= k.year <= 2025)
rows = []
for k in keys:
    g = D[k]
    if len(g) < 380: continue
    t = lambda hm: g.close.get(pd.Timestamp(f'{k} {hm}', tz=NY))
    a, z = t('15:00'), t('15:59')
    if a is None or z is None: continue
    rows.append(dict(day=pd.Timestamp(k), o=g.open.iloc[0], a=a, z=z, c1515=t('15:15'), c1530=t('15:30'), c1501=t('15:01'),
                     hh=g.loc[pd.Timestamp(f'{k} 15:01', tz=NY):pd.Timestamp(f'{k} 15:59', tz=NY)].high.max(),
                     ll=g.loc[pd.Timestamp(f'{k} 15:01', tz=NY):pd.Timestamp(f'{k} 15:59', tz=NY)].low.min()))
S = pd.DataFrame(rows); S['m'] = (S.a / S.o - 1) * 1e4
sc = S.m.abs() / S.m.abs().rolling(20).mean().shift(1); S['ev'] = sc > sc.shift(1).rolling(250, min_periods=120).quantile(.9)
E = S[S.ev & (S.day.dt.year >= 2020)].copy(); s = np.sign(E.m)
E['pts'] = s * (E.z - E.a) - 1.5
E['mae'] = np.where(s > 0, E.ll - E.a, E.a - E.hh); E['mfe'] = np.where(s > 0, E.hh - E.a, E.a - E.ll)
out = []
def P(x=''): out.append(x); print(x)
P(f'# EDLH-EXP on MNQ 2020-2025 (1 contract, net 1.5 pt)\nEvents {len(E)} (about {len(E) / 6:.0f}/yr, about {len(E) / 72:.1f}/month)')
P(f'Net per trade: mean {E.pts.mean():+.1f} pt (${E.pts.mean() * 2:+.0f}), median {E.pts.median():+.1f}, win {(E.pts > 0).mean():.0%}, total ${E.pts.sum() * 2:,.0f}')
P(f'MAE median {E.mae.median():.1f} pt (p90 {E.mae.quantile(.1):.1f}) | MFE median {E.mfe.median():.1f} (p90 {E.mfe.quantile(.9):.1f})')
for lab, col in (('15:01 (1-min delay)', 'c1501'), ('15:15', 'c1515'), ('15:30', 'c1530')):
    v = s * (E.z - E[col]) - 1.5; P(f'Entry at {lab}: mean {v.mean():+.1f} pt')
P('By side: ' + ', '.join(f'{"UP day" if k > 0 else "DOWN day"} {g.pts.mean():+.1f} pt (n{len(g)})' for k, g in E.groupby(s)))
P('By year: ' + ', '.join(f'{y} {g.pts.mean():+.1f} (n{len(g)})' for y, g in E.groupby(E.day.dt.year)))
m = E.groupby(E.day.dt.to_period('M')).pts.sum() * 2; P(f'Months with a trade {len(m)}: profitable {(m > 0).mean():.0%}, worst ${m.min():,.0f}, best ${m.max():,.0f}')
eq = E.pts.cumsum() * 2; P(f'Max drawdown ${(eq - eq.cummax()).min():,.0f}')
C = pd.read_csv('reports/mnq_caa1_filtered_trade_log_2020_2025.csv', parse_dates=['trade_date'])
ov = E.day.isin(C.trade_date).sum(); P(f'Overlap with CAA1 days: {ov}/{len(E)} (CAA1 trades are mostly mornings, so the time windows do not overlap)')
open('reports/EDLH_MNQ_DILIGENCE.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
