"""Mega-cap AMC earnings -> MNQ next RTH session, per reports/PREREG_EARNINGS_NEXTDAY_V23_30.md (MNQ 2020-2025 only)."""
import sys
import numpy as np, pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
sys.path.insert(0, '.')
NY = 'America/New_York'
E = pd.read_csv('data/sec_earnings_8k/megacap_8k_item202_2020_2026.csv')
E['acc'] = pd.to_datetime(E.accepted_utc, utc=True).dt.tz_convert(NY)
E = E[(E.acc.dt.hour >= 16) & (E.acc.dt.year <= 2025)]
ev_days = set(E.acc.dt.date)
from scripts.wsgta_method_backtest import load
M = load()['old']; M = M[~M.index.duplicated()].sort_index()          # 2020-2025 only
c = M.close; days = sorted(set(M.index.date))
rows = []
for i in range(len(days) - 1):
    d, n = days[i], days[i + 1]
    a = c.get(pd.Timestamp(f'{d} 15:59', tz=NY)); b = c.get(pd.Timestamp(f'{n} 09:29', tz=NY))
    o = M.open.get(pd.Timestamp(f'{n} 09:30', tz=NY)); z = c.get(pd.Timestamp(f'{n} 15:59', tz=NY))
    if None in (a, b, o, z) or (n - d).days > 4 or abs(b / a - 1) > .05: continue
    rows.append(dict(d=pd.Timestamp(d), R=b - a, N=z - o, ev=int(d in ev_days)))
X = pd.DataFrame(rows); X['half'] = np.where(X.d.dt.year <= 2022, 'H1', 'H2')
print(f'sessions {len(X)} | earnings nights {X.ev.sum()} (filings AMC 2020-25: {len(E)})')
Rs = X.R / X.R.std(); Z = pd.DataFrame({'R': Rs, 'ev': X.ev, 'Rxev': Rs * X.ev})
m = sm.OLS(X.N, sm.add_constant(Z)).fit(cov_type='HAC', cov_kwds={'maxlags': 5})
ps = [m.pvalues.Rxev]
print(f'E1 N ~ R + ev + R*ev: R {m.params.R:+.2f}/SD (p {m.pvalues.R:.3f}) | R*ev {m.params.Rxev:+.2f} (p {m.pvalues.Rxev:.3f}) | ev {m.params.ev:+.2f} (p {m.pvalues.ev:.3f})')
for h, g in X.groupby('half'):
    zz = pd.DataFrame({'R': g.R / X.R.std(), 'ev': g.ev, 'Rxev': g.R / X.R.std() * g.ev})
    mm = sm.OLS(g.N, sm.add_constant(zz)).fit(); print(f'   {h}: R*ev {mm.params.Rxev:+.2f} (p {mm.pvalues.Rxev:.3f}), R {mm.params.R:+.2f}')
ev = X[X.ev == 1]; ne = X[X.ev == 0]
r = stats.spearmanr(ev.R, ev.N); ps.append(r.pvalue)
print(f'E2 event nights Spearman(R,N) {r.correlation:+.3f} p {r.pvalue:.3f} (n {len(ev)}) | baseline non-event {stats.spearmanr(ne.R, ne.N).correlation:+.3f} | halves',
      {h: round(stats.spearmanr(g.R, g.N).correlation, 3) for h, g in ev.groupby('half')})
print('Holm:', np.round(multipletests(ps, method='holm')[1], 3))
h1 = ev[ev.half == 'H1']; sgn = np.sign(stats.spearmanr(h1.R, h1.N).correlation)
net = sgn * np.sign(ev.R) * ev.N - 1.5
print(f'trade (sign {sgn:+.0f} from H1): H1 {net[ev.half == "H1"].mean():+.1f} | H2 {net[ev.half == "H2"].mean():+.1f} (n {len(net[ev.half == "H2"])}, p {stats.ttest_1samp(net[ev.half == "H2"], 0).pvalue:.3f})')
