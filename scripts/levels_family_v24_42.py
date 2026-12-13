"""v24.42 per reports/PREREG_LEVELS_FAMILY_V24_42.md (Databento MNQ only)."""
import pickle
import numpy as np, pandas as pd
from numba import njit
from scipy import stats
from statsmodels.stats.multitest import multipletests

D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
days = [k for k in sorted(D) if len(D[k]) == 390]
O, H, L, C = (np.vstack([D[k][f].values for k in days]).astype(np.float64) for f in ('open', 'high', 'low', 'close'))
N = len(days); yr = np.array([k.year for k in days]); dts = pd.DatetimeIndex(days)
ADR = pd.Series(H.max(1) - L.min(1)).shift(1).rolling(20, min_periods=20).median().values
X24 = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))
X24 = pd.concat([X24['old'], X24['new']]).sort_index() if X24.get('new') is not None else X24['old']
X24 = X24[~X24.index.duplicated()]
# boundary: the 24h 09:30 open equals the RTH 09:30 open
chk = [abs(X24.open.get(pd.Timestamp(k).tz_localize('America/New_York') + pd.Timedelta(hours=9, minutes=30), np.nan) - D[k].open.iloc[0]) for k in days[::50]]
print(f"boundary 24h vs RTH 09:30 open: median |diff| {np.nanmedian(chk):.3f}, max {np.nanmax(chk):.3f}, n {np.sum(~np.isnan(chk))}")
LV = {k: np.full(N, np.nan) for k in ('PDH', 'PDL', 'PDC', 'ONH', 'ONL', 'PP', 'R1', 'S1', 'PWH', 'PWL')}
wk = dts.to_period('W-FRI')
for d in range(1, N):
    if yr[d] != yr[d - 1]: continue
    ph, pl, pc = H[d - 1].max(), L[d - 1].min(), C[d - 1, -1]
    LV['PDH'][d], LV['PDL'][d], LV['PDC'][d] = ph, pl, pc
    pp = (ph + pl + pc) / 3; LV['PP'][d], LV['R1'][d], LV['S1'][d] = pp, 2 * pp - pl, 2 * pp - ph
    t1 = pd.Timestamp(days[d]).tz_localize('America/New_York') + pd.Timedelta(hours=9, minutes=29)
    t0 = pd.Timestamp(days[d - 1]).tz_localize('America/New_York') + pd.Timedelta(hours=18)
    seg = X24.loc[t0:t1]
    if len(seg) > 200 and abs(seg.close.iloc[-1] / O[d, 0] - 1) < 0.02:
        LV['ONH'][d], LV['ONL'][d] = seg.high.max(), seg.low.min()
    prev = np.where((wk == wk[d] - 1) & (yr == yr[d]))[0]
    if len(prev) >= 3: LV['PWH'][d], LV['PWL'][d] = H[prev].max(), L[prev].min()


def entries(lv, react):
    ent = np.full(N, -1); sd = np.zeros(N)
    for d in range(N):
        x = lv[d]
        if not np.isfinite(x) or not ADR[d] > 0: continue
        above = x > C[d, 4]
        for i in range(5, 331):
            if react == 'bounce':
                if (above and H[d, i] >= x) or (not above and L[d, i] <= x): ent[d], sd[d] = i + 1, (-1 if above else 1); break
            else:
                if (above and C[d, i] > x) or (not above and C[d, i] < x): ent[d], sd[d] = i + 1, (1 if above else -1); break
    return ent, sd


@njit(cache=True)
def trail(O, H, L, C, ent, side, Rpt, cost):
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


rng = np.random.default_rng(2442); KS = (0.10, 0.15, 0.25)
A, Bm, F = yr <= 2022, (yr >= 2023) & (yr <= 2025), yr == 2026
rows = []
for name, lv in LV.items():
    for react in ('bounce', 'break'):
        ent, sd = entries(lv, react)
        for k in KS:
            r = trail(O, H, L, C, ent, sd, k * ADR, 1.5)
            a = r[A & ~np.isnan(r)]; b = r[Bm & ~np.isnan(r)]; f = r[F & ~np.isnan(r)]
            rows.append(dict(level=name, react=react, k=k, nA=len(a), A=a.mean(), pA=stats.ttest_1samp(a, 0, alternative='greater').pvalue,
                             B=b.mean(), nB=len(b), F=f.mean() if len(f) else np.nan, winA=(a > 0).mean(), ent=ent, sd=sd))
G = pd.DataFrame(rows); G['bh'] = multipletests(G.pA, method='fdr_bh')[1]
pd.set_option('display.width', 250)
print(G.drop(columns=['ent', 'sd', 'B', 'nB', 'F']).round(3).to_string(index=False))
surv = []
for i, g in G.iterrows():
    if not (g.A > 0 and g.bh < .10): continue
    nb = G[(G.level == g.level) & (G.react == g.react) & (G.k != g.k)]
    j = KS.index(g.k); nks = [KS[x] for x in (j - 1, j + 1) if 0 <= x < 3]
    if not all(nb[nb.k == kk].A.iloc[0] > 0 for kk in nks): continue
    ctl = []
    for _ in range(200):
        rs = np.where(g.ent >= 0, rng.choice([-1.0, 1.0], N), 0.0)
        rr = trail(O, H, L, C, g.ent, rs, g.k * ADR, 1.5); ctl.append(np.nanmean(rr[A]))
    if g.A > np.percentile(ctl, 95): surv.append(i)
print(f"\ndiscovery survivors: {len(surv)}")
if surv:
    S2 = G.loc[surv].copy(); ps = []
    for i, g in S2.iterrows():
        r = trail(O, H, L, C, g.ent, g.sd, g.k * ADR, 1.5); b = r[Bm & ~np.isnan(r)]
        ps.append(stats.ttest_1samp(b, 0, alternative='greater').pvalue)
    S2['pB'] = ps; S2['holm'] = multipletests(ps, method='holm')[1]
    print(S2.drop(columns=['ent', 'sd']).round(3).to_string(index=False))
else:
    print("check years not opened (no survivor)")
