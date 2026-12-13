"""v24.17 hunt loop #5 per reports/PREREG_CONVEX_ENTRY_SCAN_V24_17.md (Databento only)."""
import json, pickle
import numpy as np, pandas as pd
from numba import njit
from scipy import stats

D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
days = sorted(k for k, g in D.items() if len(g) == 390)
O, H, L, C = (np.vstack([D[k][f].values for k in days]).astype(np.float64) for f in ('open', 'high', 'low', 'close'))
yr = np.array([k.year for k in days]); N = len(days)
rng_d = H.max(1) - L.min(1); ADR = pd.Series(rng_d).shift(1).rolling(20, min_periods=20).median().values
pc = np.r_[np.nan, C[:-1, -1]]; same = np.r_[False, yr[1:] == yr[:-1]]


@njit(cache=True)
def trail(O, H, L, C, ent, side, Rpt, cost):
    """ent[d] = entry bar (-1 none); side +1/-1; returns net R per day (nan if no trade)."""
    out = np.full(len(ent), np.nan)
    for d in range(len(ent)):
        e = ent[d]
        if e < 0 or e > 389 or not (Rpt[d] > 0): continue
        s = side[d]; R = Rpt[d]; e0 = O[d, e]; stop = e0 - s * R; best = e0; px = C[d, 389]
        for i in range(e, 390):
            if s > 0:
                if L[d, i] <= stop: px = min(O[d, i], stop); break
                best = max(best, C[d, i]); stop = max(stop, best - R)
            else:
                if H[d, i] >= stop: px = max(O[d, i], stop); break
                best = min(best, C[d, i]); stop = min(stop, best + R)
        out[d] = (s * (px - e0) - cost) / R
    return out


cq = lambda x: pd.Series(x).shift(1).rolling(250, min_periods=120).quantile(2 / 3).values
ENT = {}
for s0 in range(30, 330, 30):                                                     # A: 10:00 .. 14:30
    for Ln in (15, 30, 60):
        e = s0 + Ln
        if e > 380: continue
        M = C[:, e - 1] / O[:, s0] - 1; trig = np.abs(M) > cq(np.abs(M))
        ENT[f'A {9 + (30 + s0) // 60:02d}:{(30 + s0) % 60:02d} L{Ln}'] = (np.where(trig & (M != 0), e, -1), np.sign(M))
for Nr in (15, 30, 60):                                                           # B: opening-range breakout
    hi, lo = H[:, :Nr].max(1), L[:, :Nr].min(1); ent = np.full(N, -1); sd = np.zeros(N)
    for d in range(N):
        for i in range(Nr, 271):
            if C[d, i] > hi[d]: ent[d], sd[d] = i + 1, 1; break
            if C[d, i] < lo[d]: ent[d], sd[d] = i + 1, -1; break
    ENT[f'B ORB{Nr}'] = (ent, sd)
ent = np.full(N, -1); sd = np.zeros(N)                                            # C: prior-day high/low break
for d in range(1, N):
    ph, pl = H[d - 1].max(), L[d - 1].min()
    if not same[d]: continue
    for i in range(30, 271):
        if C[d, i] > ph: ent[d], sd[d] = i + 1, 1; break
        if C[d, i] < pl: ent[d], sd[d] = i + 1, -1; break
ENT['C PDHL'] = (ent, sd)
ent = np.full(N, -1); sd = np.zeros(N)                                            # D: compression breakout
for d in range(N):
    if not ADR[d] > 0: continue
    for i in range(60, 271):
        h30, l30 = H[d, i - 30:i].max(), L[d, i - 30:i].min()
        if h30 - l30 < 0.15 * ADR[d]:
            if C[d, i] > h30: ent[d], sd[d] = i + 1, 1; break
            if C[d, i] < l30: ent[d], sd[d] = i + 1, -1; break
ENT['D COMPRESS'] = (ent, sd)
gap = np.where(same, O[:, 0] / pc - 1, np.nan); trig = np.abs(gap) > cq(np.abs(np.nan_to_num(gap)))
trig &= ~np.isnan(gap)
ENT['E GAP-FOLLOW'] = (np.where(trig, 5, -1), np.sign(np.nan_to_num(gap)))
ENT['E GAP-FADE'] = (np.where(trig, 5, -1), -np.sign(np.nan_to_num(gap)))

# boundary: hand-built day through the numba engine (long, entry 100, R 10: path 100->115 close->104 low => stop 105 hit)
o = np.full((1, 390), 100.0); h = o + 1; l = o - 1; c = o.copy(); c[0, 5:] = 115; h[0, 5:] = 116; l[0, 5:] = 114; l[0, 20] = 104; o[0, 20] = 110
r = trail(o, h, l, c, np.array([5]), np.array([1.0]), np.array([10.0]), 0.0)
assert abs(r[0] - 0.5) < 1e-9, r                                                   # stop at 115-10=105 -> +5 = +0.5R (entry o[5]=100)

dis, val, s2 = yr <= 2022, (yr >= 2023) & (yr <= 2025), yr == 2026
cells, rows = {}, []
for name, (ent, sd) in ENT.items():
    for k in (0.25, 0.15):
        ok = (ent >= 0) & (sd != 0)
        x = trail(O, H, L, C, np.where(ok, ent, -1).astype(np.int64), sd.astype(np.float64), k * ADR * np.ones(N), 1.5)
        cells[(name, k)] = (x, np.where(ok, ent, -1), sd)
        g = x[dis]; g = g[~np.isnan(g)]
        t, p = stats.ttest_1samp(g, 0) if len(g) > 20 else (np.nan, np.nan)
        rows.append(dict(cell=name, R=k, n=len(g), mean=g.mean(), win=(g > 0).mean(), avg_win=g[g > 0].mean(), avg_loss=g[g <= 0].mean(),
                         p=(p / 2 if t > 0 else 1 - p / 2) if not np.isnan(t) else np.nan,
                         **{f'y{y}': np.nanmean(x[yr == y]) for y in (2020, 2021, 2022)}))
R = pd.DataFrame(rows); ok = R.p.notna(); ps = R.p[ok].values; m = len(ps); o_ = np.argsort(ps); bh = np.empty(m)
bh[o_] = np.minimum.accumulate((ps[o_] * m / np.arange(1, m + 1))[::-1])[::-1]; R.loc[ok, 'bh'] = bh
R['surv'] = (R.bh <= .10) & (R[['y2020', 'y2021', 'y2022']] > 0).all(1)
pd.set_option('display.width', 250)
print(f'cells {m}; discovery p<.05 {(R.p < .05).sum()} (chance ~{.05 * m:.1f}); BH<=.10 {(R.bh <= .10).sum()}; survivors {R.surv.sum()}')
print(R.sort_values('p').head(15).round(3).to_string(index=False))
out = dict(cells=m, p05=int((R.p < .05).sum()), survivors=int(R.surv.sum()))
vr = []
rs = np.random.default_rng(0)
for _, r_ in R[R.surv].iterrows():
    x, ent, sd = cells[(r_.cell, r_.R)]; g = x[val]; g = g[~np.isnan(g)]; t, p = stats.ttest_1samp(g, 0); p = p / 2 if t > 0 else 1 - p / 2
    vm = (ent >= 0) & val; pl = []
    for _ in range(2000):
        rsd = rs.choice([-1.0, 1.0], N); y_ = trail(O, H, L, C, np.where(vm, ent, -1).astype(np.int64), rsd, r_.R * ADR, 1.5); pl.append(np.nanmean(y_))
    vr.append(dict(cell=r_.cell, R=r_.R, vn=len(g), vmean=g.mean(), vwin=(g > 0).mean(), vt=t, vp=p, plac95=np.quantile(pl, .95)))
if vr:
    V = pd.DataFrame(vr); pv = V.vp.values; o2 = np.argsort(pv); h2 = np.empty(len(pv)); h2[o2] = np.maximum.accumulate(pv[o2] * (len(pv) - np.arange(len(pv))))
    V['holm'] = np.minimum(h2, 1); V['valid'] = (V.vmean > 0) & (V.holm < .05) & (V.vmean > V.plac95)
    print('\nvalidation 2023-25:\n' + V.round(3).to_string(index=False)); out['validated'] = int(V.valid.sum())
    if V.valid.any():
        b = V[V.valid].sort_values('vt', ascending=False).iloc[0]; x = cells[(b.cell, b.R)][0][s2]; x = x[~np.isnan(x)]
        out['S2'] = dict(cell=f'{b.cell} R{b.R}', n=len(x), mean=float(x.mean()), PASS=bool(x.mean() > 0)); print('S2:', out['S2'])
R.to_csv('reports/convex_entry_scan_v24_17.csv', index=False); json.dump(out, open('reports/convex_entry_scan_v24_17.json', 'w'), indent=1, default=float)
print('summary', out)
