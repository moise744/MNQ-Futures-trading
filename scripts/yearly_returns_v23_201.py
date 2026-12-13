"""v23.201 descriptive: year-by-year % return in actual trade order (no bootstrap) for the three sizing modes of v23.199/v23.184."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
src = open('scripts/max_growth_sizing.py').read().split('\ndef sample')[0]; ns = {}; exec(compile(src, 'mg', 'exec'), ns)
Z = ns['Z']
MODES = [('ODM1-T 5%', 'base', 0.05, False), ('T-ADD 3.5%', 'tadd', 0.035, False), ('HIGH-GROWTH 4%', 'tadd', 0.04, True)]
for hc, lab in ((0.0, 'BACKTEST'), (0.06, 'REALISTIC (-0.06R per unit)')):
    print(f"\n=== {lab}: % return per calendar year, actual order, compounding within each year ===")
    rows = {}
    for nm, col, f, vs in MODES:
        g = Z.sort_values('day'); r = g[col].values - hc * (g.nu.values if col == 'tadd' else 1); sc = g.vs.values if vs else np.ones(len(g))
        yr = g.day.dt.year.values; out = {}
        for y in np.unique(yr):
            m = yr == y; e = 1.0
            for ri, si in zip(r[m], sc[m]): e *= 1 + min(f * si, 1) * ri
            out[y] = e - 1
        rows[nm] = out
    T = pd.DataFrame(rows); T.index.name = 'year'
    print((T * 100).round(0).astype(int).astype(str).add('%').to_string())
    for nm in T: 
        v = T[nm]; print(f"  {nm}: average year {v.mean():+.0%}, median {v.median():+.0%}, losing years {(v < 0).sum()}/{len(v)}, worst {v.min():+.0%}, best {v.max():+.0%}")
