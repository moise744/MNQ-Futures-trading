"""v24.43 per reports/PREREG_PATTERN_SCAN_V24_43.md (Databento MNQ RTH 2020-2025). The FX mirror imports patterns() and sim()."""
import pickle
import numpy as np, pandas as pd
from numba import njit
from numpy.lib.stride_tricks import sliding_window_view as swv
from scipy import stats
from statsmodels.stats.multitest import multipletests


def patterns(o, h, l, c, atr):
    M = len(c); S = {f'P{i}': np.zeros(M, np.int8) for i in range(1, 14)}
    sh1 = lambda x, k: np.r_[np.full(k, np.nan), x[:-k]]
    o1, c1, h1, l1 = sh1(o, 1), sh1(c, 1), sh1(h, 1), sh1(l, 1)
    o2, c2, h2, l2 = sh1(o, 2), sh1(c, 2), sh1(h, 2), sh1(l, 2)
    body = np.abs(c - o); rng = h - l
    with np.errstate(invalid='ignore'):
        S['P1'][(c > o) & (c1 < o1) & (o <= c1) & (c >= o1) & (body > np.abs(o1 - c1))] = 1
        S['P1'][(c < o) & (c1 > o1) & (o >= c1) & (c <= o1) & (body > np.abs(o1 - c1))] = -1
        ins = (h1 <= h2) & (l1 >= l2); S['P2'][ins & (c > h2)] = 1; S['P2'][ins & (c < l2)] = -1
        lw = np.minimum(o, c) - l; uw = h - np.maximum(o, c); big = rng >= 0.5 * atr
        S['P3'][(lw >= 2 * body) & (lw >= 0.6 * rng) & (c >= l + 2 / 3 * rng) & big] = 1
        S['P3'][(uw >= 2 * body) & (uw >= 0.6 * rng) & (c <= h - 2 / 3 * rng) & big] = -1
        small = np.abs(c1 - o1) <= 0.3 * atr
        S['P4'][((o2 - c2) >= 0.6 * atr) & small & (c > o) & (c > (o2 + c2) / 2)] = 1
        S['P4'][((c2 - o2) >= 0.6 * atr) & small & (c < o) & (c < (o2 + c2) / 2)] = -1
        b3 = 0.3 * atr; bodies = (body >= b3) & (np.abs(c1 - o1) >= b3) & (np.abs(c2 - o2) >= b3)
        S['P5'][(c > o) & (c1 > o1) & (c2 > o2) & (c > c1) & (c1 > c2) & bodies] = 1
        S['P5'][(c < o) & (c1 < o1) & (c2 < o2) & (c < c1) & (c1 < c2) & bodies] = -1
    sl = np.zeros(M, bool); shh = np.zeros(M, bool)
    sl[2:-2] = (l[2:-2] < l[1:-3]) & (l[2:-2] < l[:-4]) & (l[2:-2] < l[3:-1]) & (l[2:-2] < l[4:])
    shh[2:-2] = (h[2:-2] > h[1:-3]) & (h[2:-2] > h[:-4]) & (h[2:-2] > h[3:-1]) & (h[2:-2] > h[4:])
    lows, highs = [], []; lastH = lastL = np.nan; brokeH = brokeL = True
    for i in range(M):
        j = i - 2
        if j >= 0 and sl[j]: lows.append(j); lastL = l[j]; brokeL = False
        if j >= 0 and shh[j]: highs.append(j); lastH = h[j]; brokeH = False
        a = atr[i]
        if not np.isfinite(a) or i < 2: continue
        if not brokeH and c[i] > lastH: S['P9'][i] = 1; brokeH = True
        elif not brokeL and c[i] < lastL: S['P9'][i] = -1; brokeL = True
        for lst, arr, sgn in ((lows, l, 1), (highs, h, -1)):
            if len(lst) >= 2:
                j1, j2 = lst[-2], lst[-1]
                if i - j1 <= 30 and j2 - j1 >= 5 and abs(arr[j1] - arr[j2]) <= 0.3 * a and i > j2 + 2:
                    if sgn > 0:
                        neck = h[j1:j2 + 1].max()
                        if c[i] > neck and c[i - 1] <= neck: S['P6'][i] = 1
                    else:
                        neck = l[j1:j2 + 1].min()
                        if c[i] < neck and c[i - 1] >= neck: S['P6'][i] = -1
        if i >= 20:
            w0 = i - 20; jh = w0 + int(np.argmax(h[w0:i])); hi = h[jh]
            if jh < i - 1:
                jl = jh + int(np.argmin(l[jh:i])); lo = l[jl]; mid = lo + 0.5 * (hi - lo)
                if 0 < jl - jh <= 10 and hi - lo >= 3 * a and c[i] >= mid and c[i - 1] < mid: S['P7'][i] = 1
            jl2 = w0 + int(np.argmin(l[w0:i])); lo2 = l[jl2]
            if jl2 < i - 1:
                jh2 = jl2 + int(np.argmax(h[jl2:i])); hi2 = h[jh2]; mid2 = hi2 - 0.5 * (hi2 - lo2)
                if 0 < jh2 - jl2 <= 10 and hi2 - lo2 >= 3 * a and c[i] <= mid2 and c[i - 1] > mid2: S['P7'][i] = -1
    x = np.arange(20.0); Pm = np.linalg.pinv(np.vstack([x * x, x, np.ones(20)]).T)
    W = swv(c, 20); coef = W @ Pm.T; A_, B_ = coef[:, 0], coef[:, 1]
    with np.errstate(divide='ignore', invalid='ignore'):
        v = np.where(A_ != 0, -B_ / (2 * A_), np.nan)
        up = (A_ * 100 >= 0.5 * atr[19:]) & (v >= 5) & (v <= 15) & (W[:, -1] > W[:, 0])
        dn = (A_ * 100 <= -0.5 * atr[19:]) & (v >= 5) & (v <= 15) & (W[:, -1] < W[:, 0])
    u = np.zeros(M, np.int8); u[19:][up] = 1; u[19:][dn] = -1
    prev = np.r_[0, u[:-1]]; new = (u != 0) & (u != prev); S['P8'][new] = u[new]
    cs = pd.Series(c); z = ((cs - cs.rolling(60).mean()) / cs.rolling(60).std()).values; armL = armS = False
    for i in range(M):
        if not np.isfinite(z[i]): continue
        if z[i] < -2.5: armL = True
        if z[i] > 2.5: armS = True
        if armL and z[i] > -2: S['P10'][i] = 1; armL = False
        if armS and z[i] < 2: S['P10'][i] = -1; armS = False
    lv, bb, s_ = c[0], 0.0, 0
    for i in range(1, M):
        lp = lv; lv = 0.2 * c[i] + 0.8 * (lv + bb); bb = 0.1 * (lv - lp) + 0.9 * bb
        if np.isfinite(atr[i]) and np.sign(bb) != s_ and abs(bb) >= 0.05 * atr[i]:
            if s_ != 0: S['P11'][i] = int(np.sign(bb))
            s_ = int(np.sign(bb))
    lc = pd.Series(np.log(c)); vr = (lc.diff(4).rolling(100).var() / (4 * lc.diff().rolling(100).var())).values
    dh = pd.Series(h).shift(1).rolling(20).max().values; dl = pd.Series(l).shift(1).rolling(20).min().values
    bo = np.where(c > dh, 1, np.where(c < dl, -1, 0))
    m12 = (bo != 0) & (vr > 1.1); m13 = (bo != 0) & (vr < 0.9)
    S['P12'][m12] = bo[m12]; S['P13'][m13] = -bo[m13]
    return S


@njit(cache=True)
def sim(O, H, L, C, day, ent, side, Rpt, cost):
    """signals sorted by (day, entry minute); non-overlapping; stop + chandelier trail of Rpt on 1-minute closes; exit at the last bar."""
    out = np.full(len(day), np.nan); busy_d = -1; busy_m = -1; last = O.shape[1] - 1
    for k in range(len(day)):
        d, e, s, R = day[k], ent[k], side[k], Rpt[k]
        if not (R > 0) or e > last or (d == busy_d and e <= busy_m): continue
        e0 = O[d, e]; stop = e0 - s * R; best = e0; px = C[d, last]; x = last
        for i in range(e, last + 1):
            if s > 0:
                if L[d, i] <= stop: px = min(O[d, i], stop); x = i; break
                best = max(best, C[d, i]); stop = max(stop, best - R)
            else:
                if H[d, i] >= stop: px = max(O[d, i], stop); x = i; break
                best = min(best, C[d, i]); stop = min(stop, best + R)
        out[k] = (s * (px - e0) - cost[k]) / R; busy_d = d; busy_m = x
    return out


def resample(O, H, L, C, tf, nb):
    N = O.shape[0]; sl = slice(0, nb * tf)
    o = O[:, sl].reshape(N, nb, tf)[:, :, 0].ravel(); c = C[:, sl].reshape(N, nb, tf)[:, :, -1].ravel()
    h = H[:, sl].reshape(N, nb, tf).max(2).ravel(); l = L[:, sl].reshape(N, nb, tf).min(2).ravel()
    pc = np.r_[np.nan, c[:-1]]
    tr = np.nanmax(np.vstack([h - l, np.abs(h - pc), np.abs(l - pc)]), axis=0)
    return o, h, l, c, pd.Series(tr).rolling(14).mean().values


def run_scan(O, H, L, C, yr, trend, firstk, cost_fn, win, discovery, check, tfs, seed, label):
    N, nmin = O.shape; SIG = {}
    for tf in tfs:
        nb = nmin // tf
        o, h, l, c, atr = resample(O, H, L, C, tf, nb)
        dayi = np.repeat(np.arange(N), nb); endm = np.tile(np.arange(nb) * tf + tf - 1, N)
        P = patterns(o, h, l, c, atr)
        for pk, sg in P.items():
            idx = np.where(sg != 0)[0]; ent = endm[idx] + 1
            ok = (ent >= win[0]) & (ent <= win[1]) & ~firstk[dayi[idx]] & np.isfinite(atr[idx])
            idx, ent = idx[ok], ent[ok]
            SIG[(pk, tf)] = (dayi[idx], ent, sg[idx].astype(np.float64), atr[idx])
        print(f"{label} tf {tf}: signals per day " + ", ".join(f"{k} {len(SIG[(k, tf)][0]) / N:.2f}" for k in P), flush=True)
    rng = np.random.default_rng(seed); rows = []; keepd = {}
    for (pk, tf), (dd, ee, ss, aa) in SIG.items():
        for mtf in ('PLAIN', 'ALIGNED'):
            keep = np.ones(len(dd), bool) if mtf == 'PLAIN' else (ss == trend[dd])
            for m in (1, 2):
                r = sim(O, H, L, C, dd[keep], ee[keep], ss[keep], m * aa[keep], cost_fn(dd[keep], ee[keep]))
                y = yr[dd[keep]]; a = r[discovery(y) & ~np.isnan(r)]
                rows.append(dict(pat=pk, tf=tf, mtf=mtf, m=m, nA=len(a), A=a.mean() if len(a) else np.nan,
                                 pA=stats.ttest_1samp(a, 0, alternative='greater').pvalue if len(a) > 5 else 1.0,
                                 winA=(a > 0).mean() if len(a) else np.nan))
                keepd[len(rows) - 1] = (keep, r)
    G = pd.DataFrame(rows); G['bh'] = multipletests(G.pA.fillna(1.0), method='fdr_bh')[1]
    pd.set_option('display.width', 250); pd.set_option('display.max_rows', 500)
    print(G.round(3).to_string(index=False), flush=True)
    surv = []
    for i, g in G.iterrows():
        if not (g.A > 0 and g.bh < .10): continue
        tw = G[(G.pat == g.pat) & (G.tf == g.tf) & (G.mtf == g.mtf) & (G.m != g.m)]
        if not (tw.A.iloc[0] > 0): continue
        dd, ee, ss, aa = SIG[(g.pat, g.tf)]; k = keepd[i][0]; dsel, ssel, asel = dd[k], ss[k], aa[k]
        ctl = []
        for _ in range(200):
            em = rng.integers(win[0], win[1] + 1, len(dsel)); order = np.lexsort((em, dsel))
            rr = sim(O, H, L, C, dsel[order], em[order], ssel[order], g.m * asel[order], cost_fn(dsel[order], em[order]))
            ctl.append(np.nanmean(rr[discovery(yr[dsel[order]])]))
        G.loc[i, 'ctl95'] = np.percentile(ctl, 95)
        if g.A > np.percentile(ctl, 95): surv.append(i)
    print(f"\n{label} discovery survivors: {len(surv)}", flush=True)
    if not surv:
        print("check years not opened (no survivor)"); return G
    ps = []
    for i in surv:
        k, r = keepd[i]; g = G.loc[i]; y = yr[SIG[(g.pat, g.tf)][0][k]]; b = r[check(y) & ~np.isnan(r)]
        ps.append(stats.ttest_1samp(b, 0, alternative='greater').pvalue); G.loc[i, 'B'] = b.mean(); G.loc[i, 'nB'] = len(b)
    G.loc[surv, 'pB'] = ps; G.loc[surv, 'holmB'] = multipletests(ps, method='holm')[1]
    print(G.loc[surv].round(3).to_string(index=False))
    return G


if __name__ == '__main__':
    D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
    days = [k for k in sorted(D) if len(D[k]) == 390 and k.year <= 2025]
    O, H, L, C = (np.vstack([D[k][f].values for k in days]).astype(np.float64) for f in ('open', 'high', 'low', 'close'))
    N = len(days); yr = np.array([k.year for k in days])
    firstk = np.zeros(N, bool)
    for y in np.unique(yr): firstk[np.where(yr == y)[0][:3]] = True
    dc = C[:, -1]; ma = pd.Series(dc).rolling(20).mean().values
    trend = np.r_[np.nan, np.sign(dc[:-1] - ma[:-1])]
    print(f"MNQ sessions {N} ({days[0]:%Y-%m-%d} -> {days[-1]:%Y-%m-%d})")
    # 60-minute bars: 6 per day (09:30-15:29); nmin // 60 = 6 automatically
    run_scan(O, H, L, C, yr, trend, firstk, lambda d, e: np.full(len(d), 1.5), (10, 330),
             lambda y: y <= 2022, lambda y: (y >= 2023) & (y <= 2025), (5, 15, 60), 2443, 'MNQ')
