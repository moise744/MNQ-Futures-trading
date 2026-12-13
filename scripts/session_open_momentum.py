"""v23.104 per reports/PREREG_SESSION_OPEN_MOMENTUM_V23_104.md. Usage: python scripts/session_open_momentum.py [S2 <WINDOW>]"""
import pickle, sys
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests

C = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))
NY = 'America/New_York'
COST = 2.0
# window: (local tz, local start hh:mm, exit NY hh:mm, exit day offset relative to the window's NY date)
WIN = {'G1': (NY, '18:00', '02:59', 1), 'G2': ('Asia/Tokyo', '09:00', '02:59', None), 'G3': ('Europe/London', '08:00', '09:29', 0),
       'G4a': (NY, '08:30', '09:29', 0), 'G4b': (NY, '08:30', '15:59', 0)}


def build(X, w, roll_guard=None):
    X = X[~X.index.duplicated()].sort_index(); idx = X.index; O, Cc = X.open.values, X.close.values
    tz, hhmm, ex, off = WIN[w]
    def first_at_or_after(ts):
        i = idx.searchsorted(ts, side='left'); return i if i < len(idx) and idx[i] - ts <= pd.Timedelta(minutes=15) else -1
    def last_at_or_before(ts):
        i = idx.searchsorted(ts, side='right') - 1; return i if i >= 0 and ts - idx[i] <= pd.Timedelta(minutes=15) else -1
    dates = pd.date_range(idx[0].date(), idx[-1].date(), freq='D')
    rows = []
    for d in dates:
        start = pd.Timestamp(f'{d.date()} {hhmm}', tz=tz).tz_convert(NY)
        if start.dayofweek == 5 or (start.dayofweek == 4 and start.hour >= 17) or (start.dayofweek == 6 and start.hour < 18):
            continue                                        # weekend: market closed
        i0 = first_at_or_after(start); i4 = last_at_or_before(start + pd.Timedelta(minutes=4))
        ie = first_at_or_after(start + pd.Timedelta(minutes=5))
        exit_day = start.normalize() + pd.Timedelta(days=(off if off is not None else (1 if start.hour >= 17 else 0)))
        xt = pd.Timestamp(f'{exit_day.date()} {ex}', tz=NY)
        if xt <= start: continue
        ix = last_at_or_before(xt)
        if min(i0, i4, ie, ix) < 0 or not (i0 <= i4 < ie <= ix): continue
        if (idx[ix] - idx[i0]) > pd.Timedelta(hours=20): continue          # spans a weekend/holiday gap
        if roll_guard and roll_guard[0] <= str(start.date()) <= roll_guard[1]: continue
        M = (Cc[i4] / O[i0] - 1) * 1e4; ep, xp = O[ie], Cc[ix]
        rows.append(dict(day=start.normalize().tz_localize(None), M=M, ep=ep, xp=xp, fwd=(xp / ep - 1) * 1e4))
    T = pd.DataFrame(rows).drop_duplicates('day').reset_index(drop=True)
    cut = T.M.abs().shift(1).rolling(250, min_periods=120).quantile(2 / 3)
    T['trade'] = T.M.abs() > cut
    T['pts'] = np.where(T.trade, np.sign(T.M) * (T.xp - T.ep) - COST, np.nan)
    return T


if len(sys.argv) > 2 and sys.argv[1] == 'S2':
    w = sys.argv[2]
    old = C['old'][C['old'].index >= '2025-01-01']; full = pd.concat([old, C['new']])
    T = build(full, w, roll_guard=('2026-03-10', '2026-03-20'))
    S = T[(T.day >= '2026-01-01') & (T.day <= '2026-05-31')]
    tr = S.dropna(subset=['pts']); rho = stats.spearmanr(S.M, S.fwd)[0]
    print(f'S2 {w}: sessions {len(S)}, trades {len(tr)}, net {tr.pts.mean():+.2f} pt (${tr.pts.mean() * 2:+.2f}), win {(tr.pts > 0).mean():.0%}, '
          f'total ${tr.pts.sum() * 2:+.0f}, rho {rho:+.3f} -> PASS {bool(tr.pts.mean() > 0 and rho > 0)}')
    print('by month $:', tr.groupby(tr.day.dt.to_period('M')).pts.sum().mul(2).round(0).to_dict())
    raise SystemExit
X = C['old']                                                 # 2020-2025 only; 2026 untouched in discovery
res = {}; rng = np.random.default_rng(104); P = {}
for w in WIN:
    T = build(X, w); T['half'] = np.where(T.day.dt.year <= 2022, '20-22', '23-25')
    rho, p = stats.spearmanr(T.M, T.fwd); p1 = p / 2 if rho > 0 else 1 - p / 2
    hr = T.groupby('half').apply(lambda g: stats.spearmanr(g.M, g.fwd)[0]).round(3).to_dict()
    tr = T.dropna(subset=['pts']); th = tr.groupby('half').pts.mean().round(2).to_dict()
    raw = tr.pts + COST; d = np.sign(tr.M)
    sims = [((rng.choice([-1, 1], len(tr)) * raw * d) - COST).mean() for _ in range(1000)]
    t = stats.ttest_1samp(tr.pts, 0).statistic
    res[w] = dict(rho=rho, p1=p1, hr=hr, th=th, n=len(tr), net=tr.pts.mean(), plac=np.percentile(sims, 95), t=t)
    P[w] = tr.set_index('day').pts * 2
    print(f"{w}: sessions {len(T)} trades {len(tr)} | rho {rho:+.4f} p1 {p1:.4f} halves {hr} | trade {tr.pts.mean():+.2f} pt (${tr.pts.mean() * 2:+.2f}) halves {th} "
          f"win {(tr.pts > 0).mean():.0%} t {t:+.2f} | placebo95 {np.percentile(sims, 95):+.2f}")
h = dict(zip(res, multipletests([v['p1'] for v in res.values()], method='holm')[1]))
for w, v in res.items():
    ok = v['rho'] > 0 and all(x > 0 for x in v['hr'].values()) and h[w] < .05 and all(x > 0 for x in v['th'].values()) and v['net'] > v['plac']
    print(f"{w}: Holm {h[w]:.4f} PASS {ok}")
odm = pd.read_csv('reports/odm1_trades.csv', parse_dates=['day']); odm = odm[odm.era == 'B']
odm = pd.Series(((odm.dir * (odm.fwd / 1e4 * odm.ep) - 1.5) * 2).values, index=odm.day)
oer = pd.read_csv('reports/oer1_trades_2020_2025.csv', parse_dates=['day']).set_index('day').pts * 2
days = pd.bdate_range('2020-01-02', '2025-12-31')
J = pd.DataFrame({**{k: v.groupby(level=0).sum() for k, v in P.items()}, 'ODM1': odm.groupby(level=0).sum(), 'OER1': oer}).reindex(days).fillna(0)
print('\ncorrelations with ODM1 / OER1:\n', J.corr()[['ODM1', 'OER1']].round(3))
