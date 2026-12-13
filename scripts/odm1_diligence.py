"""v23.102 ODM1 diligence per reports/PREREG_ODM1_DILIGENCE_V23_102.md (rule frozen)."""
import sys
import numpy as np, pandas as pd
from scipy import stats
import statsmodels.api as sm
sys.path.insert(0, 'scripts')
from two_era_rule_library import load

A, B = load()
EXIT = {'10:30': 60, '12:00': 150, '14:00': 270, '15:59': 389}


def panel(S, era):
    days = sorted(S); out = []; prev_c = None
    for d in days:
        o, h, l, c = S[d]
        out.append(dict(day=d, era=era, o=o, h=h, l=l, c=c, pc=prev_c)); prev_c = c[389]
    return out


P = panel(A, 'A') + panel(B, 'B')
cost = lambda era, ep: 0.942 if era == 'A' else 1.5 / ep * 1e4


def rule(win=5, q=1 / 3, delay=0, exit_='15:59', start_off=0, mode='follow'):
    rows = []
    for r in P:
        o, c = r['o'], r['c']
        a, b = start_off, start_off + win - 1
        M = (c[b] / (o[a] if a == 0 else c[a - 1]) - 1) * 1e4
        ent = b + 1 + delay; x = EXIT[exit_]
        if ent >= x: continue
        rows.append(dict(day=r['day'], era=r['era'], M=M, ep=o[ent], fwd=(c[x] / o[ent] - 1) * 1e4,
                         gap=np.nan if r['pc'] is None else (o[0] / r['pc'] - 1) * 1e4, i_ent=ent, i_x=x))
    T = pd.DataFrame(rows)
    out = []
    for era, g in T.groupby('era', sort=False):
        g = g.reset_index(drop=True); cut = g.M.abs().shift(1).rolling(250, min_periods=120).quantile(1 - q)
        g = g[g.M.abs() > cut].copy()
        sgn = np.sign(g.M) * (1 if mode == 'follow' else -1)
        g['dir'] = sgn; g['net'] = sgn * g.fwd - [cost(e, ep) for e, ep in zip(g.era, g.ep)]
        out.append(g)
    X = pd.concat(out, ignore_index=True)
    X['sub'] = pd.cut(X.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
    return X


base = rule()
print(f"ODM1 reproduced: n {len(base)} net {base.net.mean():+.2f} bp | by sub {base.groupby('sub', observed=True).net.mean().round(2).to_dict()}")

# D1 grid
cells = []
for win in (3, 5, 10, 15):
    for qn, q in (('terc', 1 / 3), ('quart', .25), ('quint', .2)):
        for delay in (0, 1, 5):
            for ex in EXIT:
                t = rule(win, q, delay, ex); e = t.groupby('era').net.mean()
                cells.append(dict(win=win, q=qn, delay=delay, exit=ex, net=t.net.mean(), A=e.get('A'), B=e.get('B'),
                                  all4=bool((t.groupby('sub', observed=True).net.mean() > 0).all())))
G = pd.DataFrame(cells); G['both'] = (G.A > 0) & (G.B > 0); G['rank'] = G.net.rank(ascending=False)
me = G[(G.win == 5) & (G.q == 'terc') & (G.delay == 0) & (G.exit == '15:59')].iloc[0]
print(f"\nD1 grid {len(G)} cells: positive in BOTH eras {G.both.mean():.0%} (bar 70%); positive in all 4 sub-periods {G.all4.mean():.0%}; "
      f"median cell {G.net.median():+.2f} bp; ODM1 rank {int(me['rank'])}/{len(G)}")
for col in ('win', 'q', 'delay', 'exit'):
    print(f"   median by {col}:", G.groupby(col).net.median().round(2).to_dict())
G.to_csv('reports/odm1_robustness_grid.csv', index=False)

# D2 placebos
rng = np.random.default_rng(102)
sims = [(rng.choice([-1, 1], len(base)) * base.fwd - (base.dir * base.fwd - base.net)).mean() for _ in range(1000)]
print(f"\nD2 random direction: real {base.net.mean():+.2f} vs 95th pct {np.percentile(sims, 95):+.2f}")
fade = rule(mode='fade'); print(f"   mirror (fade): {fade.net.mean():+.2f} bp")
for off, lab in ((5, '09:35-09:39'), (10, '09:40-09:44')):
    t = rule(start_off=off); print(f"   later window {lab}: {t.net.mean():+.2f} bp | by sub {t.groupby('sub', observed=True).net.mean().round(2).to_dict()}")

# D3 gap confound and K1 overlap
b = base.dropna(subset=['gap']).copy()
b['y'] = b.fwd; Xr = sm.add_constant(pd.DataFrame({'sM': np.sign(b.M), 'sG': np.sign(b.gap)}))
m = sm.OLS(b.y, Xr).fit(cov_type='HC1')
print(f"\nD3 forward on sign(M) and sign(gap): sM {m.params.sM:+.2f} (p {m.pvalues.sM:.4f}), sGap {m.params.sG:+.2f} (p {m.pvalues.sG:.3f})")
w = np.sign(b.M) == np.sign(b.gap)
print(f"   first 5 min WITH the gap {b[w].net.mean():+.2f} bp (n {int(w.sum())}) | AGAINST the gap {b[~w].net.mean():+.2f} (n {int((~w).sum())})")

# D4 path (era B, points)
Bm = {r['day']: r for r in P if r['era'] == 'B'}
bb = base[base.era == 'B'].copy(); mae, mfe = [], []; st = {k: [] for k in ('0.5R', '1.0R', '1.5R', '50pt', '100pt')}
for r in bb.itertuples():
    s = Bm[r.day]; lo, hi, op = s['l'][r.i_ent:r.i_x + 1], s['h'][r.i_ent:r.i_x + 1], s['o'][r.i_ent:r.i_x + 1]
    rng5 = s['h'][:5].max() - s['l'][:5].min(); ep = r.ep; d = r.dir
    adv = (lo - ep) if d > 0 else (ep - hi); fav = (hi - ep) if d > 0 else (ep - lo); mae.append(adv.min()); mfe.append(fav.max())
    base_pts = d * (s['c'][r.i_x] - ep) - 1.5
    for k, S in (('0.5R', .5 * rng5), ('1.0R', rng5), ('1.5R', 1.5 * rng5), ('50pt', 50), ('100pt', 100)):
        lvl = ep - S if d > 0 else ep + S; hit = np.where(lo <= lvl)[0] if d > 0 else np.where(hi >= lvl)[0]
        if len(hit):
            k0 = hit[0]; fill = min(op[k0], lvl) if d > 0 else max(op[k0], lvl); st[k].append(d * (fill - ep) - 1.5)
        else:
            st[k].append(base_pts)
bb['pts'] = bb.dir * (bb.fwd / 1e4 * bb.ep) - 1.5
print(f"\nD4 era B points: net {bb.pts.mean():+.2f} | MAE median {np.median(mae):.1f}, p10 {np.percentile(mae, 10):.1f}, p1 {np.percentile(mae, 1):.1f} | MFE median {np.median(mfe):.1f}")
for k, v in st.items(): print(f"   stop {k}: {np.mean(v):+.2f} pt")

# D5 costs (era B)
print('\nD5 era B net pt by cost:', {c: round((bb.pts + 1.5 - c).mean(), 2) for c in (1.5, 3, 4.5)})

# D6 money (era B, 1 micro)
bb['usd'] = bb.pts * 2
alld = pd.DataFrame({'day': sorted(Bm)}); alld['usd'] = alld.day.map(bb.set_index('day').usd).fillna(0.0)
mon = alld.groupby(alld.day.dt.to_period('M')).usd.sum(); eq = alld.usd.cumsum()
print(f"\nD6 MNQ 2020-25, 1 micro: trades {len(bb)} ({len(bb) / 6:.0f}/yr), ${bb.usd.mean():+.2f}/trade, ${alld.usd.mean():+.2f}/trading day, win {(bb.usd > 0).mean():.0%}, "
      f"worst ${bb.usd.min():.0f}, max DD ${(eq - eq.cummax()).min():.0f}, positive months {(mon > 0).mean():.0%} of {len(mon)}, worst month ${mon.min():.0f}")
print('   by year $:', bb.groupby(bb.day.dt.year).usd.sum().round(0).to_dict())
wk = alld.groupby(alld.day.dt.to_period('W')).usd.sum().values
for lab, w in (('as backtested', wk), ('half edge', wk - wk.mean() / 2)):
    yrs = np.array([rng.choice(w, 52).cumsum() for _ in range(10000)]); end = yrs[:, -1]
    dd = (yrs - np.maximum.accumulate(np.maximum(yrs, 0), axis=1)).min(axis=1)
    print(f"   MC {lab}: median ${np.median(end):.0f}/yr (${np.median(end) / 250:.2f}/day), P(losing yr) {(end < 0).mean():.0%}, DD p99 ${np.percentile(dd, 1):.0f}, capital p99≤20% ${-np.percentile(dd, 1) / .2:,.0f}")

# D7 portfolio
caa = pd.read_csv('reports/mnq_caa1_filtered_LIMIT_trade_log_2020_2025.csv', parse_dates=['trade_date']).groupby('trade_date').net_pnl_usd.sum()
oer = pd.read_csv('reports/oer1_trades_2020_2025.csv', parse_dates=['day']).set_index('day').pts * 2
j = alld.set_index('day').usd.to_frame('odm').join(caa.rename('caa')).join(oer.rename('oer')).fillna(0)
print('\nD7 daily correlation:', j.corr().round(3).loc['odm'].to_dict())
base.to_csv('reports/odm1_trades.csv', index=False)
