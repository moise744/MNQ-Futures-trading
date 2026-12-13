"""v24.25 EXA per reports/PREREG_EXHAUSTION_ABSORPTION_V24_25.md. Discovery = 2020 MBO 1-second panels only.
2026 is computed ONLY if discovery passes (frozen rule, one shot)."""
import glob, json, sys
from collections import deque
import numpy as np, pandas as pd
from scipy import stats

PAN = 'reports/_mbo_cache/sec_panel'; TICK = 0.25; COST = 1.5; H = (5, 15, 30, 60)
WIN, LOOK, STALL, CONF, GAP = 300, 1800, 60, 300, 1800


def load(f):
    p = pd.read_parquet(f, columns=['lp', 'bv', 'sv', 'addb', 'canb', 'adda', 'cana'])
    lp = p.lp.ffill().bfill().values.astype(float)
    return lp, *(p[c].fillna(0).values.astype(float) for c in ('bv', 'sv', 'addb', 'canb', 'adda', 'cana'))


def roll(x, w):
    c = np.concatenate([[0.0], np.cumsum(x)]); out = np.full(len(x), np.nan); out[w:] = c[w + 1:] - c[1:len(x) - w + 1]
    return out


def events(lp, agg_against, agg_with, add_side, can_side, Q, Qd, Amed, mode, delay=1):
    """Long-space engine (sell exhaustion -> long). For the buy side pass -lp and swapped series.
    mode 'exa' = full order-flow sequence, 'twin' = price-only sequence."""
    n = len(lp); I5 = roll(agg_against - agg_with, WIN); out = []; nxt = LOOK
    drop5 = np.full(n, np.nan); drop5[WIN:] = lp[:-WIN] - lp[WIN:]          # positive = fell over 5 minutes
    t = LOOK
    while t < n - (STALL + CONF + 60):
        if t < nxt: t += 1; continue
        low30 = lp[t] <= lp[t - LOOK:t].min()
        trig = (I5[t] > Q and I5[t - 1] <= Q) if mode == 'exa' else (drop5[t] > Qd and drop5[t - 1] <= Qd)
        if not (trig and low30): t += 1; continue
        L, tl, j = lp[t], t, t + 1
        while j < min(n, t + 900) and j - tl < STALL:
            if lp[j] < L: L, tl = lp[j], j
            j += 1
        if j - tl < STALL: t += 1; continue
        s0, s1 = tl + 1, tl + 1 + STALL
        cw = slice(t - WIN, tl + 1)
        A = agg_against[cw].sum() / ((lp[cw].max() - L) / TICK + 1)
        fade = agg_against[s0:s1].sum() / STALL <= 0.5 * agg_against[cw].sum() / (tl + 1 - (t - WIN))
        repl = (add_side[s0:s1] - can_side[s0:s1]).sum() > 0
        nxt = t + GAP
        if mode == 'exa' and not (fade and repl and Amed is not None and A >= Amed):
            out.append(dict(t=t, A=A, traded=False)); t += 1; continue
        hi = lp[s0:s1].max(); k = s1
        while k < min(n - 1, s1 + CONF) and lp[k] <= hi: k += 1
        if k >= min(n - 1, s1 + CONF): out.append(dict(t=t, A=A, traded=False)); t += 1; continue
        e = min(n - 1, k + delay); entry = lp[e]; stop = L - TICK; r = dict(t=t, A=A, traded=True, e=e, risk=entry - stop)
        for h in H:
            end = min(n - 1, e + h * 60); path = lp[e + 1:end + 1]
            hit = np.nonzero(path <= stop)[0]
            ex = path[hit[0]] if len(hit) else lp[end]
            r[f'h{h}'] = ex - entry - COST; r[f'stop{h}'] = bool(len(hit))
        seg = lp[e:min(n, e + 3600)]; r['mfe'] = seg.max() - entry; r['mae'] = seg.min() - entry
        out.append(r); t += 1
    return out, I5, drop5


# ---------- boundary test on a hand-built day ----------
n = 23400; lp = np.full(n, 100.0); sv = np.zeros(n); bv = np.zeros(n); ab = np.zeros(n); cb = np.zeros(n)
lp[2000:2300] = np.linspace(100, 90, 300); sv[2000:2300] = 50          # selling climax, price falls 10 pts
lp[2300:2360] = 90.5; sv[2300:2360] = 5; ab[2300:2360] = 10             # stall above the low, fading, bid re-loads
lp[2360:] = 95.0                                                        # confirmation, then flat
ev, _, _ = events(lp, sv, bv, ab, cb, Q=1000, Qd=5, Amed=0, mode='exa')
tr = [x for x in ev if x['traded']]
assert len(tr) == 1 and tr[0]['e'] == 2361 and abs(tr[0]['h15'] - (95 - 95 - COST)) < 1e-9 and abs(tr[0]['risk'] - (95 - 89.75)) < 1e-9, ev
print('boundary OK: one synthetic event, entry 95.0 at second 2361, 15-min net', tr[0]['h15'], 'risk', tr[0]['risk'])

# ---------- discovery 2020 ----------
files = sorted(f for f in glob.glob(f'{PAN}/*.parquet') if '/2020-' in f.replace('\\', '/'))
histI = {s: deque(maxlen=20) for s in ('L', 'S')}; histD = {s: deque(maxlen=20) for s in ('L', 'S')}; histA = {'L': [], 'S': []}
rows = []
for f in files:
    day = pd.Timestamp(f.replace('\\', '/').split('/')[-1][:10]); lp, bv, sv, ab, cb, aa, ca = load(f)
    for side, args in (('L', (lp, sv, bv, ab, cb)), ('S', (-lp, bv, sv, aa, ca))):
        ready = len(histI[side]) == 20
        Q = np.nanpercentile(np.concatenate(histI[side]), 99) if ready else None
        Qd = np.nanpercentile(np.concatenate(histD[side]), 99) if ready else None
        Amed = np.median(histA[side]) if len(histA[side]) >= 10 else None
        I5c = roll(args[1] - args[2], WIN); d5 = np.full(len(lp), np.nan); d5[WIN:] = args[0][:-WIN] - args[0][WIN:]
        if ready:
            for mode in ('exa', 'twin'):
                ev, _, _ = events(*args, Q=Q, Qd=Qd, Amed=Amed, mode=mode)
                for x in ev:
                    if mode == 'exa': histA[side].append(x['A'])
                    if x.get('traded'): rows.append(dict(day=day, side=side, mode=mode, **{k: v for k, v in x.items() if k != 'traded'}))
        histI[side].append(I5c[~np.isnan(I5c)]); histD[side].append(d5[~np.isnan(d5)])
X = pd.DataFrame(rows); X['half'] = np.where(X.day.dt.month <= 6, 'H1', 'H2')
E, Tw = X[X['mode'] == 'exa'], X[X['mode'] == 'twin']
print(f"\n2020 discovery: panel days {len(files)} (first 20 warm-up); EXA trades {len(E)} ({E.side.value_counts().to_dict()}), twin trades {len(Tw)}")
res = {}; ps = []
for h in H:
    v = E[f'h{h}']; t = stats.ttest_1samp(v, 0); p = t.pvalue / 2 if t.statistic > 0 else 1 - t.pvalue / 2; ps.append(p)
    res[h] = dict(mean=v.mean(), median=v.median(), win=(v > 0).mean(), p=p, twin=Tw[f'h{h}'].mean(), stop_rate=E[f'stop{h}'].mean(),
                  halves=E.groupby('half')[f'h{h}'].mean().round(2).to_dict(), exMar=E[E.day.dt.month != 3][f'h{h}'].mean(),
                  by_side=E.groupby('side')[f'h{h}'].mean().round(2).to_dict())
o = np.argsort(ps); holm = np.zeros(4); run = 0
for r_, i in enumerate(o): run = max(run, min(1, (4 - r_) * ps[i])); holm[i] = run
for i, h in enumerate(H):
    r = res[h]; r['holm'] = holm[i]
    print(f"  {h:2d} min: EXA {r['mean']:+.2f} pt (median {r['median']:+.2f}, win {r['win']:.0%}, stopped {r['stop_rate']:.0%}), one-sided p {r['p']:.3f}, Holm {r['holm']:.3f} | "
          f"halves {r['halves']} | ex-March {r['exMar']:+.2f} | sides {r['by_side']} | price-only twin {r['twin']:+.2f}")
terc = pd.qcut(E.A.rank(method='first'), 3, labels=['low', 'mid', 'high']); dose = E.groupby(terc, observed=True).h15.mean().round(2).to_dict()
r = res[15]
T1 = bool(r['p'] < .05 and min(r['halves'].values()) > 0 and r['exMar'] > 0); F1 = bool(r['mean'] > r['twin']); F2 = bool(dose['high'] >= dose['low'])
print(f"  dose (15 min, absorption terciles): {dose}\n  MFE / MAE median (60 min window): {E.mfe.median():+.2f} / {E.mae.median():+.2f} pt; risk to stop median {E.risk.median():.2f} pt")
print(f"  T1 {T1} | F1 EXA > twin {F1} | F2 dose {F2} -> DISCOVERY PASS {T1 and F1 and F2}")
json.dump(dict(res={str(k): v for k, v in res.items()}, dose=dose, T1=T1, F1=F1, F2=F2, n=len(E), n_twin=len(Tw)),
          open('reports/exhaustion_absorption_v24_25.json', 'w'), indent=1, default=float)
