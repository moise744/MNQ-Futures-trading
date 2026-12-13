"""v23.100 OER1 diligence battery per reports/PREREG_OER1_DILIGENCE_V23_100.md. MNQ 24h 2020-2025 only; OER1 frozen."""
import pickle
import numpy as np, pandas as pd
from scipy import stats

X = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))['old']
X = X[~X.index.duplicated()].sort_index()
TZ = 'America/New_York'
idx = X.index; O, H, L, C = (X[c].values for c in ('open', 'high', 'low', 'close'))
pos = pd.Series(np.arange(len(X)), index=idx)


def p(day, hhmm, kind='close'):
    """Position of the bar to use at a clock time when that exact minute may be missing (thin overnight minutes):
    closes -> last bar at or before the time; opens -> first bar at or after the time. Max 15 minutes away, else -1."""
    ts = pd.Timestamp(f'{day} {hhmm}', tz=TZ)
    if kind == 'close':
        i = idx.searchsorted(ts, side='right') - 1
        return i if i >= 0 and ts - idx[i] <= pd.Timedelta(minutes=15) else -1
    i = idx.searchsorted(ts, side='left')
    return i if i < len(idx) and idx[i] - ts <= pd.Timedelta(minutes=15) else -1


rth = X.between_time('09:30', '15:59'); cnt = rth.groupby(rth.index.date).size()
days = [d for d in sorted(set(rth.index.date)) if cnt[d] >= 380]
VIX = pd.read_csv('data/cboe/VIX_History.csv'); VIX['DATE'] = pd.to_datetime(VIX.DATE); VIX = VIX.set_index('DATE').CLOSE
REL = set(pd.to_datetime(pd.read_csv('data/econ_calendar/cpi_nfp_dates_2020_2024.csv').iloc[:, 0]).dt.date)

rows = []
for d0, d1 in zip(days[:-1], days[1:]):
    if d0.year != d1.year or (pd.Timestamp(d1) - pd.Timestamp(d0)).days > 4:
        continue
    need = {k: p(d0, k, 'open' if k in ('09:30', '16:00', '16:05', '16:15') else 'close')
            for k in ('09:30', '13:59', '14:29', '14:59', '15:14', '15:29', '15:44', '15:49', '15:59', '16:00', '16:05', '16:15')}
    nxt = {k: p(d1, k, 'open') for k in ('03:00', '06:00', '08:00', '09:30')}
    if min(list(need.values()) + list(nxt.values())) < 0:
        continue
    c = lambda k: C[need[k]]
    r = dict(day=pd.Timestamp(d0), d1=pd.Timestamp(d1), fri=pd.Timestamp(d0).dayofweek == 4, o930=O[need['09:30']],
             c1359=c('13:59'), c1429=c('14:29'), c1459=c('14:59'), c1514=c('15:14'), c1529=c('15:29'), c1544=c('15:44'),
             c1549=c('15:49'), c1559=c('15:59'), e1600=O[need['16:00']], e1605=O[need['16:05']], e1615=O[need['16:15']],
             x0300=O[nxt['03:00']], x0600=O[nxt['06:00']], x0800=O[nxt['08:00']], x0930=O[nxt['09:30']],
             i0=need['16:00'], i1=nxt['09:30'], rel=d1 in REL)
    v = VIX[VIX.index < pd.Timestamp(d0)]; r['vix'] = v.iloc[-1] if len(v) else np.nan
    rows.append(r)
N = pd.DataFrame(rows); N['half'] = np.where(N.day.dt.year <= 2022, '20-22', '23-25')
print(f'nights {len(N)}')
bp = lambda a, b: (b / a - 1) * 1e4


def rule(sig, q, entry, exitc, cost=2.0, frame=N):
    s = sig.shift(1)
    hi = sig > s.rolling(250, min_periods=120).quantile(1 - q); lo = sig < s.rolling(250, min_periods=120).quantile(q)
    m = hi | lo; d = np.where(hi, -1, 1)
    pts = d * (frame[exitc] - frame[entry]) - cost
    return pd.DataFrame({'day': frame.day, 'half': frame.half, 'dir': d, 'pts': pts})[m.values]


E = bp(N.c1529, N.c1559)
base = rule(E, 1 / 3, 'e1600', 'x0930')
print(f"OER1 reproduced: n {len(base)} net {base.pts.mean():+.2f} pt | halves {base.groupby('half').pts.mean().round(2).to_dict()}")

# D1 robustness grid
wins = {'15': bp(N.c1544, N.c1559), '30': E, '45': bp(N.c1514, N.c1559), '60': bp(N.c1459, N.c1559)}
cells = []
for w, sig in wins.items():
    for qn, q in (('terc', 1 / 3), ('quart', .25), ('quint', .2)):
        for ent in ('e1600', 'e1605', 'e1615'):
            for ex in ('x0300', 'x0600', 'x0800', 'x0930'):
                t = rule(sig, q, ent, ex); h = t.groupby('half').pts.mean()
                cells.append(dict(win=w, q=qn, entry=ent, exit=ex, n=len(t), net=t.pts.mean(), h1=h.get('20-22'), h2=h.get('23-25')))
G = pd.DataFrame(cells); G['both'] = (G.h1 > 0) & (G.h2 > 0)
G['rank'] = G.net.rank(ascending=False)
oer = G[(G.win == '30') & (G.q == 'terc') & (G.entry == 'e1600') & (G.exit == 'x0930')].iloc[0]
print(f"\nD1 grid: {len(G)} cells; positive in both halves {G.both.mean():.0%}; median cell {G.net.median():+.2f} pt; OER1 rank {int(oer['rank'])}/{len(G)}")
print('   by window:', G.groupby('win').net.median().round(2).to_dict(), '| by exit:', G.groupby('exit').net.median().round(2).to_dict(),
      '| by entry:', G.groupby('entry').net.median().round(2).to_dict(), '| by cut:', G.groupby('q').net.median().round(2).to_dict())
G.to_csv('reports/oer1_robustness_grid.csv', index=False)

# D2 placebos
rng = np.random.default_rng(100)
raw = base.pts + 2.0
sims = [((rng.choice([-1, 1], len(base)) * (raw * base.dir)) - 2.0).mean() for _ in range(1000)]
print(f"\nD2 random direction: real {base.pts.mean():+.2f} vs 95th pct {np.percentile(sims, 95):+.2f}")
for name, sig in (('13:59-14:29', bp(N.c1359, N.c1429)), ('14:29-14:59', bp(N.c1429, N.c1459)), ('previous day 15:29-15:59', E.shift(1)),
                  ('15:29-15:49 only', bp(N.c1529, N.c1549)), ('15:50-15:59 only', bp(N.c1549, N.c1559))):
    t = rule(sig, 1 / 3, 'e1600', 'x0930'); rho = stats.spearmanr(sig, bp(N.e1600, N.x0930), nan_policy='omit')[0]
    print(f"   {name:26s}: rho {rho:+.3f} | fade net {t.pts.mean():+.2f} pt | halves {t.groupby('half').pts.mean().round(2).to_dict()}")

# D3 path risk
B = base.copy(); B['i0'] = N.loc[B.index, 'i0'].values; B['i1'] = N.loc[B.index, 'i1'].values; B['ep'] = N.loc[B.index, 'e1600'].values
mae, mfe = [], []
stops = {50: [], 75: [], 100: [], 150: []}
for r in B.itertuples():
    lo, hi, op = L[r.i0:r.i1], H[r.i0:r.i1], O[r.i0:r.i1]
    adv = (lo - r.ep) if r.dir > 0 else (r.ep - hi); fav = (hi - r.ep) if r.dir > 0 else (r.ep - lo)
    mae.append(adv.min()); mfe.append(fav.max())
    for S in stops:
        lvl = r.ep - S if r.dir > 0 else r.ep + S
        hit = np.where(lo <= lvl)[0] if r.dir > 0 else np.where(hi >= lvl)[0]
        if len(hit):
            k = hit[0]; fill = min(op[k], lvl) if r.dir > 0 else max(op[k], lvl)
            stops[S].append(r.dir * (fill - r.ep) - 2.0)
        else:
            stops[S].append(r.pts)
B['mae'], B['mfe'] = mae, mfe
print(f"\nD3 MAE pts: median {np.median(mae):.1f}, p10 {np.percentile(mae, 10):.1f}, p1 {np.percentile(mae, 1):.1f} | MFE median {np.median(mfe):.1f}")
for S, v in stops.items():
    v = pd.Series(v, index=B.index)
    print(f"   stop {S:3d} pt: net {v.mean():+.2f} | halves {pd.Series(v.values, index=B.half.values).groupby(level=0).mean().round(2).to_dict()} | stopped {(v < -S + 1).mean():.0%} | worst {v.min():.0f}")

# D4 where it lives
B['vix'] = N.loc[B.index, 'vix'].values; B['rel'] = N.loc[B.index, 'rel'].values; B['fri'] = N.loc[B.index, 'fri'].values
B['against'] = (np.sign(E.loc[B.index]) != np.sign(N.loc[B.index, 'c1529'] - N.loc[B.index, 'o930'])).values
B['vq'] = pd.qcut(B.vix, 3, labels=['low', 'mid', 'high'])
print(f"\nD4 Mon-Thu {B[~B.fri].pts.mean():+.2f} (n {int((~B.fri).sum())}) | Fri {B[B.fri].pts.mean():+.2f} (n {int(B.fri.sum())})")
print('   VIX tercile:', B.groupby('vq', observed=True).pts.mean().round(2).to_dict())
print(f"   last half hour AGAINST the day {B[B.against].pts.mean():+.2f} (n {int(B.against.sum())}) vs WITH {B[~B.against].pts.mean():+.2f}")
print(f"   next morning CPI/NFP {B[B.rel].pts.mean():+.2f} (n {int(B.rel.sum())}) vs other {B[~B.rel].pts.mean():+.2f}")
print('   by year (pts/night):', B.groupby(B.day.dt.year).pts.mean().round(2).to_dict())
print('   long vs short:', B.groupby('dir').pts.mean().round(2).to_dict())

# D5 costs
print('\nD5 net by cost:', {c: round((B.pts + 2.0 - c).mean(), 2) for c in (2, 3, 4, 6)})

# D6 Monte Carlo (1 micro, $2/pt), whole weeks bootstrap, nights with no trade = 0
allN = N[['day']].copy(); allN['usd'] = 0.0; allN.loc[B.index, 'usd'] = B.pts * 2
wk = allN.groupby(allN.day.dt.to_period('W')).usd.sum().values
for lab, w in (('as backtested', wk), ('half edge', wk - wk.mean() / 2)):
    yrs = np.array([rng.choice(w, 52).cumsum() for _ in range(10000)])
    end = yrs[:, -1]; dd = (yrs - np.maximum.accumulate(np.maximum(yrs, 0), axis=1)).min(axis=1)
    cap = -np.percentile(dd, 1) / 0.20
    print(f"D6 {lab}: median ${np.median(end):.0f}/yr (${np.median(end) / 250:.2f}/trading day), P(losing year) {(end < 0).mean():.0%}, "
          f"1-yr DD p50 ${np.percentile(dd, 50):.0f} p99 ${np.percentile(dd, 1):.0f}, capital for p99 DD <= 20%: ${cap:,.0f}")

# D7 portfolio fit
caa = pd.read_csv('reports/mnq_caa1_filtered_LIMIT_trade_log_2020_2025.csv', parse_dates=['trade_date']).groupby('trade_date').net_pnl_usd.sum()
j = allN.set_index('day').usd.to_frame('oer').join(caa.rename('caa'), how='left').fillna(0)
print(f"\nD7 daily P&L correlation OER1 vs CAA1: {j.corr().iloc[0, 1]:+.3f}")
B.to_csv('reports/oer1_trades_2020_2025.csv', index=False)
