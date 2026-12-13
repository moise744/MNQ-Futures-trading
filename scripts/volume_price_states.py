"""Volume x price-behaviour states, per reports/PREREG_VOLUME_PRICE_STATES_V23_56.md (MNQ 2020-2025 only; S2 sealed)."""
import sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
import engine.live_signals as LS
from engine.corpus import load_continuous_front_month
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
full = load_continuous_front_month(roll_adjust=True); full = full[full.index < pd.Timestamp('2026-01-01', tz='UTC')]
rth = to_rth(full); rth['trade_date'] = rth.index.date
hi = rth.groupby('trade_date').high.max(); lo = rth.groupby('trade_date').low.min(); ds = sorted(hi.index)
PH = {ds[i]: hi[ds[i - 1]] for i in range(1, len(ds))}; PL = {ds[i]: lo[ds[i - 1]] for i in range(1, len(ds))}
vr = rth.volume / rth.volume.rolling(20 * 390, min_periods=390).mean().shift(1); vth = LS.mnq_caa1_causal_vol_threshold(vr)
C = pd.read_csv('reports/mnq_caa1_filtered_trade_log_2020_2025.csv'); caa1 = pd.to_datetime(C.entry_ts, utc=True).dt.tz_convert('America/New_York')
caa1_by_day = caa1.groupby(caa1.dt.date).apply(list).to_dict()
o, h, l, c = (rth[k].to_numpy() for k in ('open', 'high', 'low', 'close')); td = rth.trade_date.to_numpy(); idx = rth.index
rng1 = pd.Series(h - l, index=idx); med = rng1.groupby(td).transform(lambda s: s.shift(1).rolling(60, min_periods=20).median()).to_numpy()
heavy = (vr >= vth).to_numpy(); tm = idx.hour * 60 + idx.minute
ev = []; seen = set()
for i in np.flatnonzero(heavy):
    if not (9 * 60 + 35 <= tm[i] <= 15 * 60 + 30) or i < 16 or not np.isfinite(med[i]) or med[i] <= 0: continue
    if i + 15 >= len(c) or td[i + 15] != td[i]: continue
    d = td[i]; ph, pl = PH.get(d, np.nan), PL.get(d, np.nan)
    if np.isfinite(ph):
        tol = .10 * (ph - pl)
        if (h[i] >= ph - tol and l[i] <= ph + tol) or (h[i] >= pl - tol and l[i] <= pl + tol): continue
    if any(abs((idx[i] - t).total_seconds()) < 1800 for t in caa1_by_day.get(d, [])): continue
    r = h[i] - l[i]; clv = (c[i] - l[i]) / r if r > 0 else .5; m = med[i]; st = None; s = 0
    if r >= 4 * m: st, s = 'S4', int(np.sign(c[i] - o[i]))
    elif r >= 2 * m and clv >= .8: st, s = 'S1', 1
    elif r >= 2 * m and clv <= .2: st, s = 'S1', -1
    elif r >= 2 * m and h[i] > h[i - 1] and clv <= .3: st, s = 'S2', -1
    elif r >= 2 * m and l[i] < l[i - 1] and clv >= .7: st, s = 'S2', 1
    elif r <= m: st, s = 'S3', -int(np.sign(c[i] - c[i - 15]))
    if st is None or s == 0 or (d, st) in seen: continue
    seen.add((d, st)); ev.append(dict(day=pd.Timestamp(d), st=st, r5=s * (c[i + 5] - c[i]) - 1.5, r15=s * (c[i + 15] - c[i]) - 1.5))
E = pd.DataFrame(ev); E['half'] = np.where(E.day.dt.year <= 2022, 'H1', 'H2')
out = []
def Pr(x=''): out.append(x); print(x)
Pr('# Volume x price-behaviour states (heavy-volume RTH minutes away from CAA1 and the prior-day levels; net 1.5 pt)\n')
Pr('| State | Horizon | n | per year | Mean net | p | 2020-22 | 2023-25 |'); Pr('|---|---|---|---|---|---|---|---|')
rows = []
for st in ('S1', 'S2', 'S3', 'S4'):
    G = E[E.st == st]
    if st == 'S4':   # sign estimated on 2020-22 only
        for hz in ('r5', 'r15'):
            sg = np.sign(G[G.half == 'H1'][hz].mean() + 1.5); G = G.assign(**{hz: sg * (G[hz] + 1.5) - 1.5})
    for hz in ('r5', 'r15'):
        p = stats.ttest_1samp(G[hz], 0).pvalue; rows.append(p)
        Pr(f'| {st} | {hz[1:]} min | {len(G)} | {len(G) / 6:.0f} | {G[hz].mean():+.2f} | {p:.3f} | {G[G.half == "H1"][hz].mean():+.2f} | {G[G.half == "H2"][hz].mean():+.2f} |')
Pr('\nHolm (8 tests): ' + ', '.join(f'{x:.3f}' for x in multipletests(rows, method='holm')[1]))
open('reports/VOLUME_PRICE_STATES_RESULTS.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
