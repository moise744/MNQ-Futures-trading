"""D2N logic on a held-out instrument and 50 years of history: S&P 500 cash index daily OHLC (local ^GSPC file, 1970-2026).

D2N (MNQ): prior day closes BELOW the prior day's value-area low (VAL) and its own CLV > 1/3 (a weak, not clean, breakdown) -> long next session
from ~10:00 to the close. The daily-OHLC PROXY (declared before running; approximation, disclosed):
  VALproxy_{t-1} = low_{t-1} + 0.30 * (high_{t-1} - low_{t-1})   (neighbours 0.20 / 0.40 reported, no other tuning)
  BELOW_t   = close_t < VALproxy_{t-1};  CLV_t = (close_t - low_t)/(high_t - low_t);  D2N-proxy = BELOW & CLV > 1/3
  Target = next-day OPEN -> CLOSE return (a proxy for 10:00 -> close; gross %, no cost).
  Baselines: ALL days; BELOW & CLV <= 1/3 (what D2N excludes); OTHER.
Eras: 1970-1989, 1990-2007, 2008-2019 (all FRESH relative to MNQ's 2020-2025 discovery sample) and 2020-2026 (overlaps the discovery sample).
Pre-registered expectation: D2N-proxy mean > ALL and > BELOW-lowCLV in the fresh eras. A negative result does NOT falsify D2N (the proxy is coarse);
a positive one would support the general mechanism on a held-out instrument."""
import json
import numpy as np, pandas as pd
import sys
sys.path.insert(0, '.')
from engine.features.significance import block_bootstrap_mean, block_bootstrap_difference

j = json.load(open(r'C:\Users\USER\Desktop\MNQ-Futures-trading\data\external_macro\sp500_raw_full_history.json'))['chart']['result'][0]
q = j['indicators']['quote'][0]
d = pd.DataFrame({'o': q['open'], 'h': q['high'], 'l': q['low'], 'c': q['close']}, index=pd.to_datetime(j['timestamp'], unit='s').normalize())
d = d[~d.index.duplicated()].dropna()
rng = d['h'] - d['l']
print('days', len(d), d.index.min().date(), d.index.max().date(), ' share with zero range:', round((rng <= 0).mean(), 3))
d = d[(d['h'] - d['l']) > 0]
d['ret_oc_next'] = (d['c'] / d['o'] - 1).shift(-1)
clv = (d['c'] - d['l']) / (d['h'] - d['l'])
ERAS = [('1970-1989', '1970-01-01', '1989-12-31'), ('1990-2007', '1990-01-01', '2007-12-31'), ('2008-2019', '2008-01-01', '2019-12-31'), ('2020-2026', '2020-01-01', '2026-12-31'), ('ALL', '1970-01-01', '2026-12-31')]
for frac in [0.30, 0.20, 0.40]:
    val = d['l'].shift(1) + frac * (d['h'] - d['l']).shift(1)
    below = d['c'] < val
    grp = pd.Series('OTHER', index=d.index)
    grp[below & (clv > 1 / 3)] = 'D2N'
    grp[below & (clv <= 1 / 3)] = 'BELOWlow'
    D = pd.DataFrame({'r': d['ret_oc_next'], 'g': grp}).dropna()
    print('\nVAL fraction %.2f%s' % (frac, '  (PRIMARY)' if frac == 0.30 else '  (neighbour)'))
    for nm, lo, hi in ERAS:
        s = D.loc[lo:hi]
        if len(s) < 200:
            continue
        a = s[s.g == 'D2N']['r'].values * 1e4
        allr = s['r'].values * 1e4
        b = s[s.g == 'BELOWlow']['r'].values * 1e4
        o = s[s.g == 'OTHER']['r'].values * 1e4
        if len(a) < 30:
            print('  %-10s D2N n=%d too few' % (nm, len(a)))
            continue
        r_all = block_bootstrap_difference(list(a), list(allr), block_size_a=1, block_size_b=5, n_bootstrap=2000)
        r_b = block_bootstrap_difference(list(a), list(b), block_size_a=1, block_size_b=5, n_bootstrap=2000)
        print('  %-10s D2N n=%4d mean %+6.1fbp hit %.2f | ALL %+5.1f | BELOWlow n=%4d %+6.1f | OTHER %+5.1f | D2N-ALL %+6.1f (p%.2f)  D2N-BELOWlow %+6.1f (p%.2f)' % (
            nm, len(a), a.mean(), (a > 0).mean(), allr.mean(), len(b), b.mean(), o.mean(), r_all.point_estimate, r_all.p_value, r_b.point_estimate, r_b.p_value))
