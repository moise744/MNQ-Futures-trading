"""v23.171 per reports/PREREG_SMALL_STOP_BE_TRAIL_V23_171.md: small stop -> breakeven -> trail on ODM1, NQES1, CAA1, OER1."""
import itertools, pickle, sys
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, E0, END
GRID = list(itertools.product((0.25, 0.5, 1.0), (0.5, 1.0), (0.5, 1.0)))          # (s, b, t)


def manage(O, H, L, C, e, R, s, b, t):
    """Mirrored long space. Stop-first intrabar; fill at the stop or the bar open if gapped; updates on closes."""
    stop = e - s * R; best = e; be = False
    for i in range(len(C)):
        if L[i] <= stop: return min(O[i], stop)
        best = max(best, C[i])
        if not be and best - e >= b * R: be = True; stop = max(stop, e)
        if be: stop = max(stop, best - t * R)
    return C[-1]


def manage_close(Sc, So, U, s, b, t):
    """Closes-only spread path (NQES1, v23.163 mechanics): stop on a close, exit at the next minute's open."""
    stop = -s * U; best = 0.0; be = False
    for i in range(len(Sc) - 1):
        if Sc[i] <= stop: return So[i + 1]
        best = max(best, Sc[i])
        if not be and best >= b * U: be = True; stop = max(stop, 0.0)
        if be: stop = max(stop, best - t * U)
    return Sc[-1]


def streak(x):
    m = c = 0
    for v in x: c = c + 1 if v < 0 else 0; m = max(m, c)
    return m


rows = []                                      # long format: strategy, set, trade id, variant, net, R (same unit as net)
A, B = load()
# ---------- ODM1 (bp) ----------
for era, S in (('A', A), ('B', B)):
    for k, tr in enumerate(entries(S, era)[0]):
        o, h, l, c = tr['a']; d = tr['dir']; ep = o[E0]
        O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
        R = 0.25 * tr['adr'] / 1e4 * ep; cost = 0.942 if era == 'A' else 1.5 / ep * 1e4; bp = lambda x: (x - O[E0]) / ep * 1e4 - cost
        base = dict(strat='ODM1', set='sel' if era == 'A' else 'val', id=f'{era}{k}', Rn=R / ep * 1e4, day=tr['day'])
        rows.append({**base, 'var': 'BASE_nostop', 'net': bp(C[END])})
        rows.append({**base, 'var': 'BASE_ODM1T', 'net': sum((x - e) / ep * 1e4 for e, x in sim(tr)) - cost * len(sim(tr))})
        sl = slice(E0, END + 1)
        for s, b_, t in GRID:
            rows.append({**base, 'var': f's{s}_b{b_}_t{t}', 'net': bp(manage(O[sl], H[sl], L[sl], C[sl], O[E0], R, s, b_, t))})
print('ODM1 done', flush=True)
# ---------- NQES1 (bp), sessions from the v23.163 builder ----------
src = open('scripts/nqes1_trade_management.py').read().split('\nA = run(')[0]
ns = {}; exec(compile(src, 'nqes1_tm', 'exec'), ns)
C24 = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))['old']; C24 = C24[~C24.index.duplicated()].sort_index()
for era, (NQ, SP) in (('A', (ns['cfd']('USATECHIDXUSD', '2012-01-01', '2019-12-31'), ns['cfd']('USA500IDXUSD', '2012-01-01', '2019-12-31'))),
                      ('B', (C24, ns['cfd']('USA500IDXUSD', '2019-01-01', '2025-12-31')))):
    T = ns['sessions'](NQ, SP, era); D = pd.DataFrame([{k: x[k] for k in ('day', 'R', 'rng', 'cost')} for x in T])
    D['cut'] = D.R.abs().shift(1).rolling(250, min_periods=120).quantile(2 / 3); D['U'] = 0.25 * D.rng.shift(1).rolling(20, min_periods=10).median()
    for k, (x, r) in enumerate(zip(T, D.itertuples())):
        if not (abs(r.R) > r.cut) or np.isnan(r.U) or (era == 'B' and not ('2020-01-01' <= str(r.day.date()) <= '2025-12-31')): continue
        sg = np.sign(r.R); Sc, So = sg * x['Sc'], sg * x['So']
        base = dict(strat='NQES1', set='sel' if era == 'A' else 'val', id=f'{era}{k}', Rn=r.U, day=r.day)
        rows.append({**base, 'var': 'BASE_nostop', 'net': Sc[-1] - r.cost})
        for s, b_, t in GRID: rows.append({**base, 'var': f's{s}_b{b_}_t{t}', 'net': manage_close(Sc, So, r.U, s, b_, t) - r.cost})
print('NQES1 done', flush=True)
# ---------- CAA1 (points), 2020-22 select / 2023-25 validate ----------
adr = pd.Series({d: B[d][1].max() - B[d][2].min() for d in sorted(B)}); adr20 = adr.shift(1).rolling(20, min_periods=20).median()
for k, p in enumerate(pickle.load(open('reports/_intraday_cache/caa1_paths.pkl', 'rb'))):
    a = adr20.get(p['date'])
    if a is None or np.isnan(a): continue
    d = p['d']; hi, lo, cl = p['hi'], p['lo'], p['cl']
    H, L, C = (hi, lo, cl) if d > 0 else (-lo, -hi, -cl); e = p['entry'] * d
    O = np.minimum(np.r_[e, C[:-1]], H)                                       # open proxy: previous close, capped by the bar high
    R = 0.049 * a; yr = p['date'].year
    base = dict(strat='CAA1', set='sel' if yr <= 2022 else 'val', id=f'c{k}', Rn=R, day=p['date'])
    rows.append({**base, 'var': 'BASE_15min', 'net': C[14] - e - 1.5})
    for s, b_, t in GRID:
        rows.append({**base, 'var': f's{s}_b{b_}_t{t}', 'net': manage(O[:15], H[:15], L[:15], C[:15], e, R, s, b_, t) - e - 1.5})
        rows.append({**base, 'strat': 'CAA1_90', 'var': f's{s}_b{b_}_t{t}', 'net': manage(O, H, L, C, e, R, s, b_, t) - e - 1.5})
    rows.append({**base, 'strat': 'CAA1_90', 'var': 'BASE_15min', 'net': C[14] - e - 1.5})
print('CAA1 done', flush=True)
# ---------- OER1 (points), 2020-22 select / 2023-25 validate ----------
Xo = C24; o_, h_, l_, c_ = (Xo[k].values for k in ('open', 'high', 'low', 'close'))
rth = Xo.between_time('09:30', '15:59'); dr = rth.groupby(rth.index.date).agg(hi=('high', 'max'), lo=('low', 'min'), n=('close', 'size'))
dr = dr[dr.n >= 380]; rr = (dr.hi - dr.lo); rr.index = pd.to_datetime(rr.index); adr_o = rr.rolling(20, min_periods=20).median()   # includes day d0 (known at 16:00)
OE = pd.read_csv('reports/oer1_trades_2020_2025.csv', parse_dates=['day'])
for k, r in OE.iterrows():
    a = adr_o.get(r.day)
    if a is None or np.isnan(a): continue
    d = int(r.dir); sl = slice(int(r.i0), int(r.i1))
    O, H, L, C = (o_[sl], h_[sl], l_[sl], c_[sl]) if d > 0 else (-o_[sl], -l_[sl], -h_[sl], -c_[sl])
    C = np.r_[C[:-1], d * o_[int(r.i1)]] if len(C) else C                    # last 'close' = the frozen exit (next 09:30 open)
    e = d * r.ep; R = 0.25 * a
    base = dict(strat='OER1', set='sel' if r.day.year <= 2022 else 'val', id=f'o{k}', Rn=R, day=r.day)
    rows.append({**base, 'var': 'BASE_nostop', 'net': r.pts})
    for s, b_, t in GRID: rows.append({**base, 'var': f's{s}_b{b_}_t{t}', 'net': manage(O, H, L, C, e, R, s, b_, t) - e - 2.0})
print('OER1 done', flush=True)

Z = pd.DataFrame(rows)
chk = Z[(Z.strat == 'OER1') & (Z['var'] == 'BASE_nostop')].net.mean()
print(f"boundaries: ODM1 era A/B no-stop {Z[(Z.strat == 'ODM1') & (Z['var'] == 'BASE_nostop')].groupby('set').net.mean().round(2).to_dict()} (exp +9.26/+7.98) | "
      f"ODM1-T {Z[(Z.strat == 'ODM1') & (Z['var'] == 'BASE_ODM1T')].groupby('set').net.mean().round(2).to_dict()} (exp +4.55/+4.59) | "
      f"NQES1 no-stop {Z[(Z.strat == 'NQES1') & (Z['var'] == 'BASE_nostop')].groupby('set').net.mean().round(2).to_dict()} (exp +3.27/+2.79) | OER1 {chk:+.2f} (exp +7.59)")
sh = lambda x: x.mean() / x.std()
ps, out = [], []
for st in ('ODM1', 'NQES1', 'CAA1', 'CAA1_90', 'OER1'):
    G = Z[Z.strat == st]; sel = G[G.set == 'sel']; val = G[G.set == 'val']
    cells = [v for v in G['var'].unique() if not v.startswith('BASE')]
    pick = max(cells, key=lambda v: sh(sel[sel['var'] == v].net))
    bases = [v for v in G['var'].unique() if v.startswith('BASE')]
    vb = {b: val[val['var'] == b].net for b in bases}; vp = val[val['var'] == pick].net
    tt = stats.ttest_1samp(vp, 0); p1 = tt.pvalue / 2 if tt.statistic > 0 else 1 - tt.pvalue / 2
    ok = all(sh(vp) > sh(x) for x in vb.values()) and vp.mean() > 0 and p1 < .05
    ps.append(p1); out.append((st, pick, ok))
    unit = 'bp' if st in ('ODM1', 'NQES1') else 'pt'
    print(f"\n=== {st} ({unit}) | selected on selection set: {pick} (sel Sharpe {sh(sel[sel['var'] == pick].net):.3f}) ===")
    for nm, x in list(vb.items()) + [(pick, vp)]:
        Rm = val[val['var'] == nm].Rn.mean(); w, ls = x[x > 0], x[x <= 0]
        print(f"  VAL {nm:18s} n {len(x)} | mean {x.mean():+.2f} | Sharpe {sh(x):.3f} | win {len(w) / len(x):.0%} | avg win {w.mean():+.1f} / avg loss {ls.mean():+.1f} | worst {x.min():+.1f} "
              f"| longest losing run {streak(x.values)} | ~breakeven exits {(x.abs() < 0.15 * Rm + 2).mean():.0%}")
    allc = pd.DataFrame({v: [sh(sel[sel['var'] == v].net), sh(val[val['var'] == v].net), val[val['var'] == v].net.mean()] for v in cells}, index=['selSh', 'valSh', 'valMean']).T
    print(f"  cells beating every baseline Sharpe on BOTH sets: {int(((allc.selSh > max(sh(sel[sel['var'] == b].net) for b in bases)) & (allc.valSh > max(sh(x) for x in vb.values()))).sum())} of {len(cells)}")
hp = multipletests(ps, method='holm')[1]
for (st, pick, ok), p, h in zip(out, ps, hp): print(f"{st}: pick {pick} | val one-sided p {p:.4f}, Holm {h:.3f} | PASS {bool(ok)}")
Z.to_csv('reports/small_stop_be_trail_v23_171.csv', index=False)
