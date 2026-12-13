"""v24.14 hunt loop #2: DIX1 diligence per reports/PREREG_DIX1_DILIGENCE_V24_14.md (Databento 2020-25; 2026 not used here)."""
import json, pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from odm1t_levers import sim, net_bp
from odm1t_mid_tier import tiers
from engine.ml import data

G = pd.read_csv('data/external_macro/squeezemetrics_dix_gex.csv', parse_dates=['date']).set_index('date').sort_index()
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
rows = []
for k, g in sorted(D.items()):
    if len(g) != 390: continue
    adr = None
    rows.append(dict(day=pd.Timestamp(k), o=g.open.iloc[0], c=g.close.iloc[-1], c12=g.close.iloc[149], hi=g.high.max(), lo=g.low.min(),
                     lows=g.low.values, highs=g.high.values, closes=g.close.values))
X = pd.DataFrame(rows).set_index('day')
X['rng'] = X.hi - X.lo; X['adr'] = X.rng.shift(1).rolling(20).median()
X['rth'] = (X.c / X.o - 1) * 1e4; X['net'] = (X.c - X.o - 1.5) / X.o * 1e4
X['on'] = (X.o / X.c.shift(1) - 1) * 1e4; X['cc'] = (X.c / X.c.shift(1) - 1) * 1e4
same_yr = X.index.year == pd.Series(X.index).shift(1).dt.year.values           # roll adjustment is per year: drop year-boundary nights
X.loc[~same_yr, ['on', 'cc']] = np.nan
X = X[X.index.year <= 2025]; X['h'] = np.where(X.index.year <= 2022, 'H1', 'H2')


def flag(win, q, lag=0):
    z = (G.dix - G.dix.shift(1).rolling(win).mean()) / G.dix.shift(1).rolling(win).std()
    hi = (z > z.shift(1).rolling(250, min_periods=120).quantile(q)).astype(float)
    lo = (z < z.shift(1).rolling(250, min_periods=120).quantile(1 - q)).astype(float)
    P = pd.DataFrame(dict(hi=hi, lo=lo)).shift(lag)
    P = P.reindex(P.index.union(X.index)).ffill().shift(1).reindex(X.index)          # value known before session d
    return P.hi.fillna(0).astype(bool), P.lo.fillna(0).astype(bool)


def excess(m, col='net'):
    return {h: (X[(X.h == h) & m][col].mean(), X[(X.h == h) & m][col].mean() - X[(X.h == h) & ~m][col].mean()) for h in ('H1', 'H2')}


HI, LO = flag(60, 2 / 3); out = {}
print('frozen rule HIGH days:', int(HI.sum()), ' boundary (v24.13 2020-22 HIGH net +7.07):', round(X[(X.h == 'H1') & HI].net.mean(), 2))
d0 = {col: {h: (round(X[(X.h == h) & HI][col].mean(), 2), round(X[(X.h == h) & ~HI][col].mean(), 2)) for h in ('H1', 'H2')} for col in ('on', 'rth', 'cc')}
print('\nD0 (HIGH, other) mean bp:', json.dumps(d0)); out['D0'] = d0
grid = []
for w in (40, 60, 90):
    for q in (0.6, 2 / 3, 0.75):
        e = excess(flag(w, q)[0]); grid.append(dict(win=w, q=round(q, 3), **{f'{h}_net': round(v[0], 2) for h, v in e.items()}, **{f'{h}_exc': round(v[1], 2) for h, v in e.items()}))
Gd = pd.DataFrame(grid); Gd['ok'] = (Gd[['H1_net', 'H2_net', 'H1_exc', 'H2_exc']] > 0).all(1)
print('\nD1 neighbours:\n' + Gd.to_string(index=False)); out['D1'] = dict(ok=int(Gd.ok.sum()), PASS=bool(Gd.ok.sum() >= 7))
pooled = lambda m: X[m].net.mean() - X[~m].net.mean()
st = pooled(flag(60, 2 / 3, lag=3)[0]); fr = pooled(HI)
out['D2'] = dict(frozen=round(fr, 2), stale3=round(st, 2), PASS=bool(st < fr / 2)); print('\nD2 placebo:', out['D2'])
S = data.sessions()['B']
T = pd.Series({pd.Timestamp(t['day']): net_bp(t, sim(t)) for t in tiers(S, 'B') if t['tier'] == 'TOP'})
dp = pd.DataFrame(dict(dix=X.net.where(HI, 0.0), odm=T.reindex(X.index).fillna(0.0)))
out['D3'] = dict(corr=round(dp.dix.corr(dp.odm), 3), share_odm_days=round(float(HI[T.index.intersection(X.index)].sum() / HI.sum()), 3))
print('D3 overlap:', out['D3'])
H = X[HI].copy()
H['mae'] = [(row.lows.min() - row.o) for row in H.itertuples()]; H['mfe'] = [(row.highs.max() - row.o) for row in H.itertuples()]
def stop_net(row):
    R = 0.25 * row.adr; hit = np.flatnonzero(row.lows <= row.o - R)
    px = row.o - R if len(hit) else row.c
    return (px - row.o - 1.5) / row.o * 1e4
H['stop1R'] = [stop_net(r) for r in H.itertuples()]; H['x12'] = (H.c12 - H.o - 1.5) / H.o * 1e4
out['D4'] = dict(mae_med_pt=round(H.mae.median(), 1), mae_p10=round(H.mae.quantile(.1), 1), mfe_med_pt=round(H.mfe.median(), 1),
                 hold_bp=round(H.net.mean(), 2), stop1R_bp=round(H.stop1R.mean(), 2), exit12_bp=round(H.x12.mean(), 2))
print('D4 path:', out['D4'])
sh = -X.rth - 1.5 / X.o * 1e4
out['D5'] = {h: round(sh[(X.h == h) & LO].mean(), 2) for h in ('H1', 'H2')}; print('D5 short LOW days:', out['D5'])
json.dump(out, open('reports/dix1_diligence_v24_14.json', 'w'), indent=1, default=float)
