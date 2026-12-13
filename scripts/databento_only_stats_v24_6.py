"""v24.6 descriptive: all ODM1-T money-management statistics recomputed on DATABENTO DATA ONLY (owner rule v24.5).

Trades: frozen ODM1-T and ODM1-T-ADD on Databento MNQ RTH sessions 2020-2025 (engine.ml.data.sessions) and, for information only,
Jan-May 2026 (Databento MBO-built bars in reports/_intraday_cache/rth_days.pkl). No Dukascopy data is loaded.
Account: $500 start; ruin = equity <= $125. Monte Carlo: whole-month bootstrap, 36 months, 10,000 paths, 2020-25 trades only.
Realistic = each unit's R cut by 0.06. Output: reports/databento_only_stats_v24_6.json (feeds the $500 Account Playbook page)."""
import json, pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd

from engine.ml import data
from two_era_rule_library import to_sessions
from odm1t_levers import entries, sim, net_bp, E0
ns = {}; exec(compile(open('scripts/odm1t_protected_add.py').read().split('\nA, B = load()')[0], 'tadd', 'exec'), ns); TADD = ns['tadd']

S = dict(data.sessions()['B'])                                             # Databento 2020-2025
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))        # + Jan-May 2026 (Databento MBO bars), info only
S.update(to_sessions(pd.concat([g for k, g in D.items() if k.year == 2026]).sort_index(), ['open', 'high', 'low', 'close']))
V = pd.read_csv('data/cboe/VXN_History.csv'); V['DATE'] = pd.to_datetime(V.DATE); V = V.set_index('DATE').CLOSE.astype(float).sort_index()
vmed = V.rolling(250, min_periods=120).median()
rows = []
for t in entries(S, 'B')[0]:
    x, u2, R, ep = TADD(t); e0 = t['a'][0][E0] * (1 if t['dir'] > 0 else -1)
    r1 = (x - e0 - 1.5) / R; r2 = ((x - u2 - 1.5) / R) if u2 is not None else 0.0
    d = t['day']; vx = V[V.index < d]; vm = vmed[vmed.index < d]
    vs = float(np.clip(vm.iloc[-1] / vx.iloc[-1], 0.5, 2.0)) if len(vx) and vm.iloc[-1] == vm.iloc[-1] else 1.0
    rows.append(dict(day=d, base=net_bp(t, sim(t)) / (0.25 * t['adr']), tadd=r1 + r2, nu=1 + (u2 is not None), vs=vs,
                     usd1=(net_bp(t, sim(t)) / 1e4 * t['a'][0][E0]) * 2.0, risk_pts=0.25 * t['adr'] / 1e4 * t['a'][0][E0]))
Z = pd.DataFrame(rows).sort_values('day').reset_index(drop=True)
H = Z[Z.day.dt.year <= 2025].reset_index(drop=True); F26 = Z[Z.day.dt.year == 2026].reset_index(drop=True)
print(f"Databento only: {len(H)} trades 2020-25 (mean {H.base.mean():+.4f}R; v24.5 reference +0.1355), {len(F26)} in Jan-May 2026")

CFG = {'ODM1-T 2%': ('base', 0.02, False), 'ODM1-T 3%': ('base', 0.03, False), 'ODM1-T 4%': ('base', 0.04, False),
       'ODM1-T 5%': ('base', 0.05, False), 'ODM1-T 6%': ('base', 0.06, False), 'ODM1-T 8%': ('base', 0.08, False),
       'ODM1-T 10%': ('base', 0.10, False), 'Protected add 3.5%': ('tadd', 0.035, False), 'High-growth 4% (add + VXN)': ('tadd', 0.04, True)}


def r_of(g, col, hc): return g[col].values - hc * (g.nu.values if col == 'tadd' else 1.0)


def mc(g, col, f, vsc, hc, n=10000, start=500.0, fixed=None):
    idx = list(g.groupby(g.day.dt.to_period('M')).indices.values()); rng = np.random.default_rng(246)
    paths = [np.concatenate([idx[rng.integers(len(idx))] for _ in range(36)]) for _ in range(n)]
    L = max(len(p) for p in paths); I = np.zeros((n, L), int); M = np.zeros((n, L), bool)
    for k, p in enumerate(paths): I[k, :len(p)] = p; M[k, :len(p)] = True
    r = r_of(g, col, hc)[I]; sc = (g.vs.values if vsc else np.ones(len(g)))[I]
    e = np.full(n, start); dead = np.zeros(n, bool)
    for j in range(L):
        live = M[:, j] & ~dead
        step = (fixed * r[:, j]) if fixed else np.minimum(f * sc[:, j], 1.0) * e * r[:, j]
        e = np.where(live, e + step, e); dead |= live & (e <= 0.25 * start)
    return dict(median=float(np.median(e)), p10=float(np.percentile(e, 10)), p90=float(np.percentile(e, 90)), ruin=float(dead.mean()))


def path(g, col, f, vsc, start=500.0, fixed=None):
    e = start; pk = start; dd = 0.0; eq = []; ruined = False
    for r, v, d in zip(r_of(g, col, 0.0), g.vs.values if vsc else np.ones(len(g)), g.day):
        e += (fixed * r) if fixed else min(f * v, 1.0) * e * r; pk = max(pk, e); dd = min(dd, e / pk - 1); eq.append([str(d.date()), round(e, 2)])
        if e <= 0.25 * start: ruined = True; break
    s = pd.Series([x[1] for x in eq], index=pd.to_datetime([x[0] for x in eq]))
    start_y = pd.concat([pd.Series([start], index=[s.index[0] - pd.Timedelta(days=1)]), s]).groupby(lambda t: t.year)
    first = {y: g_.iloc[0] for y, g_ in start_y}; prev = start; yrs = {}
    for y, g_ in s.groupby(s.index.year):
        yrs[int(y)] = round(g_.iloc[-1] / prev - 1, 4); prev = g_.iloc[-1]
    mon = s.groupby(s.index.to_period('M')).last(); mret = mon.pct_change(); mret.iloc[0] = mon.iloc[0] / start - 1
    lose = (r_of(g, col, 0.0) <= 0).astype(int); st = m = 0
    for v in lose: st = st + 1 if v else 0; m = max(m, st)
    return dict(end=round(e, 2), max_dd=round(dd, 4), ruined=ruined, years=yrs, win_months=round(float((mret > 0).mean()), 3),
                months=int(len(mret)), worst_month=round(float(mret.min()), 4), streak=int(m), curve=eq)


out = {'meta': dict(source='Databento MNQ 1-minute 2020-2025 (+ Jan-May 2026 Databento MBO bars, information only)', trades=len(H),
                    first=str(H.day.min().date()), last=str(H.day.max().date()), trades_2026=len(F26), start=500,
                    per_trade=dict(mean_R=round(H.base.mean(), 4), win=round(float((H.base > 0).mean()), 3), best_R=round(H.base.max(), 2),
                                   worst_R=round(H.base.min(), 2), per_year=round(len(H) / ((H.day.max() - H.day.min()).days / 365.25), 1),
                                   usd_per_trade_1micro=round(H.usd1.mean(), 2), median_risk_usd_1micro=round(float((H.risk_pts * 2).median()), 0),
                                   tadd_mean_R=round(H.tadd.mean(), 4), add_rate=round(float((H.nu == 2).mean()), 3)),
                    yearly_R=H.groupby(H.day.dt.year).base.agg(['mean', 'size']).round(3).reset_index().values.tolist()), 'configs': {}}
for name, (col, f, vsc) in CFG.items():
    p = path(Z, col, f, vsc)                                                 # actual order incl. 2026 (2026 shown separately)
    out['configs'][name] = dict(backtest=mc(H, col, f, vsc, 0.0), realistic=mc(H, col, f, vsc, 0.06), actual=p)
    print(f"{name:28s} MC median ${out['configs'][name]['backtest']['median']:>7,.0f} ruin {out['configs'][name]['backtest']['ruin']:.1%} | realistic ${out['configs'][name]['realistic']['median']:>6,.0f} ruin {out['configs'][name]['realistic']['ruin']:.1%} | actual ${p['end']:,.0f} DD {p['max_dd']:.0%} streak {p['streak']}")
for fx in (10, 25):
    out['configs'][f'Fixed ${fx}'] = dict(backtest=mc(H, 'base', None, False, 0.0, fixed=fx), realistic=mc(H, 'base', None, False, 0.06, fixed=fx),
                                          actual=path(Z, 'base', None, False, fixed=fx))
    print(f"Fixed ${fx}: realistic ruin {out['configs'][f'Fixed ${fx}']['realistic']['ruin']:.1%}")
json.dump(out, open('reports/databento_only_stats_v24_6.json', 'w'), separators=(',', ':'))
print('written reports/databento_only_stats_v24_6.json')
