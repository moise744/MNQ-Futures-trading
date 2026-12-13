"""v24.12 VSM per reports/PREREG_VOLUME_SESSION_MAP_V24_12.md. Databento MNQ only. 2026 is read only for the final one-shot."""
import json, pickle, sys
import numpy as np, pandas as pd
from scipy import stats

D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
days = sorted(k for k, g in D.items() if len(g) == 390)
A = {f: np.vstack([D[k][f].values for k in days]) for f in ('open', 'close', 'volume')}
yr = np.array([k.year for k in days]); N = len(days)
print(f'{N} full sessions {days[0]}..{days[-1]}')
# boundary: hand check on the first day, window 10:00-10:14
k0 = days[0]; g = D[k0]; m_hand = g.close.iloc[44] / g.open.iloc[30] - 1


def causal_q(x, q=2 / 3):
    return pd.Series(x).shift(1).rolling(250, min_periods=120).quantile(q).values


def cell_returns(s0, L, gate, side, H):
    """net bp per trade for every day (nan if no trade)."""
    o, c, v = A['open'], A['close'], A['volume']
    e = s0 + L
    if e >= 389: return None
    x = min(e + H, 389) if H else 389
    M = c[:, e - 1] / o[:, s0] - 1
    vol = v[:, s0:e].sum(1); rv = vol / pd.Series(vol).shift(1).rolling(20, min_periods=20).mean().values
    trig = np.abs(M) > causal_q(np.abs(M))
    if gate == 'HEAVY': trig &= rv > causal_q(rv)
    sgn = np.sign(M) * (1 if side == 'FOLLOW' else -1)
    ep = o[:, e]; xp = c[:, x]
    net = (sgn * (xp / ep - 1) * 1e4) - 1.5 / ep * 1e4
    net[~trig | (sgn == 0)] = np.nan
    return net, (e, x)


starts = [i * 30 for i in range(12)]
cells = []
for s0 in starts:
    for L in (5, 15, 30):
        for gate in ('ALL', 'HEAVY'):
            for side in ('FOLLOW', 'FADE'):
                for H in (30, 60, 0):
                    r = cell_returns(s0, L, gate, side, H)
                    if r is None: continue
                    cells.append(dict(start=f'{9 + (30 + s0) // 60:02d}:{(30 + s0) % 60:02d}', s0=s0, L=L, gate=gate, side=side, H=H or 'close', net=r[0]))
assert abs(cell_returns(30, 15, 'ALL', 'FOLLOW', 0)[0].shape[0] - N) == 0
print(f'boundary: day {k0} 10:00-10:14 move {m_hand * 1e4:+.2f} bp (hand) ; cells {len(cells)}')

dis, val, s2 = yr <= 2022, (yr >= 2023) & (yr <= 2025), yr == 2026


def tt(x):
    x = x[~np.isnan(x)]
    if len(x) < 20: return len(x), np.nan, np.nan, np.nan
    t, p = stats.ttest_1samp(x, 0); return len(x), x.mean(), t, (p / 2 if t > 0 else 1 - p / 2)


rows = []
for c in cells:
    n, mu, t, p = tt(c['net'][dis])
    by = [np.nanmean(c['net'][yr == y]) for y in (2020, 2021, 2022)]
    rows.append(dict({k: c[k] for k in ('start', 'L', 'gate', 'side', 'H')}, n=n, mean=mu, t=t, p=p, y20=by[0], y21=by[1], y22=by[2]))
R = pd.DataFrame(rows); ok = R.p.notna()
ps = R.p[ok].values; m = len(ps); order = np.argsort(ps); bh = np.empty(m)
bh[order] = np.minimum.accumulate((ps[order] * m / np.arange(1, m + 1))[::-1])[::-1]
R.loc[ok, 'bh'] = bh
R['surv'] = (R.bh <= 0.10) & (R[['y20', 'y21', 'y22']] > 0).all(1)
pd.set_option('display.width', 250)
print(f'\nvalid cells {m}; discovery p<.05: {(R.p < .05).sum()} (chance ~{0.05 * m:.0f}); BH<=.10: {(R.bh <= .10).sum()}; survivors: {R.surv.sum()}')
print('\ntop 15 discovery cells:\n' + R.sort_values('p').head(15).round(3).to_string(index=False))
out = dict(cells=m, p05=int((R.p < .05).sum()), bh10=int((R.bh <= .10).sum()), survivors=int(R.surv.sum()))
if R.surv.any():
    S = R[R.surv].copy(); vv = []
    for i in S.index:
        c = cells[i]; n, mu, t, p = tt(c['net'][val]); vr = dict(vn=n, vmean=mu, vt=t, vp=p)
        if c['gate'] == 'HEAVY':
            j = next(k for k, d in enumerate(cells) if d['s0'] == c['s0'] and d['L'] == c['L'] and d['side'] == c['side'] and d['H'] == c['H'] and d['gate'] == 'ALL')
            vr['beats_all'] = bool(np.nanmean(c['net'][dis]) > np.nanmean(cells[j]['net'][dis]) and np.nanmean(c['net'][val]) > np.nanmean(cells[j]['net'][val]))
        vv.append(vr)
    S = pd.concat([S.reset_index(), pd.DataFrame(vv)], axis=1)
    pv = S.vp.fillna(1).values; o2 = np.argsort(pv); h = np.empty(len(pv)); h[o2] = np.maximum.accumulate(pv[o2] * (len(pv) - np.arange(len(pv)))); S['holm'] = np.minimum(h, 1)
    S['valid'] = (S.vmean > 0) & (S.holm < .05) & S.get('beats_all', pd.Series(True, index=S.index)).fillna(True).astype(bool)
    print('\nsurvivors -> validation 2023-25:\n' + S.round(3).to_string(index=False)); out['validated'] = int(S.valid.sum())
    V = S[S.valid & (S.start != '09:30')]
    if len(V):
        b = V.sort_values('vt', ascending=False).iloc[0]; c = cells[int(b['index'])]
        rng = np.random.default_rng(0); x = c['net'][val]; base = x[~np.isnan(x)]
        n, mu, t, p = tt(c['net'][s2]); x2 = c['net'][s2]; x2 = x2[~np.isnan(x2)]
        out['s2'] = dict(cell=f"{b.start} L{b.L} {b.gate} {b.side} H{b.H}", n=int(len(x2)), mean=float(x2.mean()) if len(x2) else None, PASS=bool(len(x2) and x2.mean() > 0))
        print('\nS2 one-shot:', out['s2'])
json.dump(out, open('reports/volume_session_map_v24_12.json', 'w'), indent=1); R.to_csv('reports/volume_session_map_v24_12_discovery.csv', index=False)
print('\nsummary', out)
