"""CAA1 volatility-scaled sizing vs flat, pre-declared single rule (no tuning): micros_t = round(base * median(ATR20) / ATR20_t), ATR20 = mean
RTH range of the 20 sessions BEFORE t (causal), clipped to [1, 2*base]. Compared on daily Sharpe and the GAU50 Earn2Trade bootstrap.
Engineering on inspected 2020-2025 data; CAA1 frozen (signal/exit unchanged)."""
import numpy as np, pandas as pd
exec(open('scripts/earn2trade_prop_sim.py').read().split('res = {}')[0])
rng_d = pd.Series({pd.Timestamp(k): D[k].high.max() - D[k].low.min() for k in sorted(D) if 2019 <= k.year <= 2025})
ATR = rng_d.rolling(20).mean().shift(1)
med = ATR[(ATR.index.year >= 2020)].median(); print('median ATR20 pts', round(med, 1))
rngr = np.random.default_rng(5); WK = pd.Series(CAL).dt.to_period('W'); weeks = [list(np.where(WK == w)[0]) for w in WK.unique()]
tgt, ddl, dll, fee = ACCTS['GAU50 / TCP50']
def daily_sized(tab, base, scaled):
    out = {}
    for d, g in tab.groupby('day'):
        m = int(np.clip(round(base * med / ATR.asof(d)), 1, 2 * base)) if scaled else base
        cum = worst = 0.0
        for r in g.itertuples(): worst = min(worst, cum + r.mae * 2 * m); cum += r.net * 2 * m
        out[d] = (cum, min(worst, cum))
    return out
def boot(dmp, n=4000):
    vals = [dmp.get(c, (0.0, 0.0)) for c in CAL]; res = []
    for _ in range(n):
        bal = hw = best = 0.0; d = 0; st = 'open'
        while d < 750 and st == 'open':
            for i in weeks[rngr.integers(len(weeks))]:
                d += 1; pnl, worst = vals[i]
                if worst <= -dll or bal + worst <= hw - ddl: st = 'fail'; break
                bal += pnl; hw = max(hw, bal); best = max(best, pnl)
                if bal >= tgt and best < 0.3 * bal: st = 'pass'; break
        res.append((st, d))
    o = pd.DataFrame(res, columns=['st', 'd']); p = (o.st == 'pass').mean()
    return p, o[o.st == 'pass'].d.median(), (np.ceil(o.d / 21) * fee).mean() / p if p else np.nan
cal = pd.DatetimeIndex(CAL)
print('edge | base | sizing | daily Sharpe | worst day $ | P(pass) | days | fees per pass')
for nm, tab in (('backtest', CAA1), ('realistic', CAA1R)):
    for base in (3, 4, 5):
        for sc in (False, True):
            dmp = daily_sized(tab, base, sc); s = pd.Series({k: v[0] for k, v in dmp.items()}).reindex(cal, fill_value=0.0)
            w = min(v[1] for v in dmp.values()); p, dd, fpp = boot(dmp)
            print(f'{nm:9s} | {base} | {"vol-scaled" if sc else "flat":10s} | {s.mean() / s.std():.3f} | {w:7.0f} | {p:.2f} | {dd:5.0f} | {fpp:6.0f}')
