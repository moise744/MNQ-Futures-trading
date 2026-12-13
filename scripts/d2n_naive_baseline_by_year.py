"""D2N naive-baseline and per-year check on the full 2020-2025 OHLCV history (lesson from the FX macro program: every lead must beat its naive baseline).

For EVERY next RTH session (entry = close of 10:00 minute bar like D2N, exit = last RTH minute close), classify the day by the PRIOR trading day:
  ALL        : every session (unconditional intraday drift baseline)
  BELOW-any  : prior close < prior VAL (any CLV)                      (D2A, the broader breakdown set)
  BELOW-lowCLV: prior close < prior VAL and CLV <= 1/3              (the complement inside breakdown: what D2N excludes)
  D2N        : prior close < prior VAL and CLV > 1/3                 (frozen rule)
  OTHER      : everything else
Pre-declared question: does D2N beat ALL, BELOW-lowCLV and OTHER (difference of means, block bootstrap by day), in every calendar year,
gross points per contract (cost 1.5pt shown separately). Per-year loading as in the D2N full-history script."""
import sys
from datetime import date
sys.path.insert(0, '.')
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_daytrading_family import rth_days
from scripts.hs_combined_design_audit import build_signals
from engine.features.significance import block_bootstrap_mean, block_bootstrap_difference

rows = []
for year in range(2020, 2026):
    minute = load_continuous_front_month(start=date(year, 1, 1), end=date(year, 12, 31))
    profile = build_corrected_ohlc_profile(minute)
    _, profile = build_signals(profile)
    days = rth_days(minute)
    p = profile.dropna(subset=['prior_val', 'atr']).copy()
    rng = p['high'] - p['low']
    p['clv'] = np.where(rng > 0, (p['close'] - p['low']) / rng, np.nan)
    p['below'] = p['close'] < p['prior_val']
    all_dates = sorted(profile['date_only'].tolist())
    nxt = {a: b for a, b in zip(all_dates[:-1], all_dates[1:])}
    for _, r in p.iterrows():
        n = nxt.get(r['date_only'])
        g = days.get(n) if n is not None else None
        if g is None or len(g) < 30:
            continue
        pts = float(g['close'].iloc[-1]) - float(g['close'].iloc[29])
        if r['below'] and r['clv'] > 1 / 3:
            k = 'D2N'
        elif r['below']:
            k = 'BELOW-lowCLV'
        else:
            k = 'OTHER'
        rows.append((n, year, k, pts))
    print(year, 'sessions so far', len(rows), flush=True)
D = pd.DataFrame(rows, columns=['d', 'yr', 'k', 'pts']).sort_values('d')
D['ALL'] = True
print('\nN by group:', D['k'].value_counts().to_dict(), ' total sessions', len(D))
COST = 1.5
print('\nMEAN gross points per session by group and year (n):')
tab = D.pivot_table(index='yr', columns='k', values='pts', aggfunc=['mean', 'count']).round(1)
print(tab.to_string())
print('\nALL sessions mean %.2f pts (n=%d)' % (D['pts'].mean(), len(D)))
for k in ['D2N', 'BELOW-lowCLV', 'OTHER']:
    x = D[D.k == k]['pts']
    print('%-13s n=%4d mean %+7.2f  hit %.2f' % (k, len(x), x.mean(), (x > 0).mean()))
d2n = D[D.k == 'D2N']['pts'].values
for nm, other in [('vs ALL', D['pts'].values), ('vs BELOW-lowCLV', D[D.k == 'BELOW-lowCLV']['pts'].values), ('vs OTHER', D[D.k == 'OTHER']['pts'].values)]:
    r = block_bootstrap_difference(list(d2n), list(other), block_size_a=1, block_size_b=5, n_bootstrap=3000)
    print('D2N %-16s diff %+7.2f pts  p=%.3f' % (nm, r.point_estimate, r.p_value))
r = block_bootstrap_mean(list(d2n - COST), block_size=1, n_bootstrap=3000)
print('D2N net of 1.5pt: mean %+.2f  p=%.3f' % (np.mean(d2n - COST), r.p_value))
print('\nper-year D2N minus ALL-sessions mean:')
for y, g in D.groupby('yr'):
    print('  %d  D2N %+7.2f (n=%d) | ALL %+7.2f | excess %+7.2f' % (y, g[g.k == 'D2N']['pts'].mean(), (g.k == 'D2N').sum(), g['pts'].mean(), g[g.k == 'D2N']['pts'].mean() - g['pts'].mean()))
