"""§5.1 test #3: weekly jobless-claims information state -> MNQ (pre-registered: reports/PREREG_CLAIMS_INFORMATION_STATE_V23_20.md).
Discovery on MNQ 2020-2025 only (S2 2026 never computed on). Layer K + OHLCV bars.
Items: ALFRED ICSA first prints, first_known = actual release date 08:30 ET, read via engine.pit.information_state."""
import pickle, sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, '.')
from engine.pit import information_state
NY = 'America/New_York'
C = pd.read_csv('data/prerelease/claims/claims_first_prints.csv').sort_values('vintage_date')
C = C[~C.week_ending.duplicated(keep='first')].reset_index(drop=True)          # first vintage per week = first print
C['first_known'] = pd.to_datetime(C.vintage_date + ' 08:30').dt.tz_localize(NY)
items = C.assign(source='ICSA', period=C.week_ending, value=C.first_print, status='first_print')[['source', 'period', 'value', 'status', 'first_known']]
# boundary check: week 2020-03-21 first print 3,283,000 released 2020-03-26
assert C.set_index('week_ending').loc['2020-03-21', 'first_print'] == 3283000

def surprise_at(t):
    """claims surprise of the latest release known at t, computed ONLY from the information state at t."""
    st = information_state(items, t).sort_values('first_known')
    if len(st) < 5: return None, None
    last = st.iloc[-1]; prev = st.value.iloc[-5:-1]
    return last.first_known, np.log(last.value) - np.log(prev.mean())

D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
ranges = pd.Series({pd.Timestamp(k): v.high.max() - v.low.min() for k, v in D.items()}).sort_index()
R = []
for _, c in C.iterrows():
    day = pd.Timestamp(c.vintage_date).date()
    if not (pd.Timestamp('2020-01-01').date() <= day < pd.Timestamp('2026-01-01').date()) or day not in D: continue
    fk, s = surprise_at(pd.Timestamp(f'{day} 09:29', tz=NY))
    if fk is None or fk.date() != day: continue          # the release must be the item known that morning
    g = D[day]; atr = ranges[ranges.index < pd.Timestamp(day)].iloc[-20:].mean()
    R.append(dict(day=pd.Timestamp(day), s=s, rth=g.close.iloc[-1] - g.open.iloc[0], rng=(g.high.max() - g.low.min()) / atr))
X = pd.DataFrame(R).dropna(subset=['rng']); X['half'] = np.where(X.day.dt.year <= 2022, '2020-22', '2023-25')
covid = (X.day >= '2020-03-01') & (X.day <= '2020-06-30')
print(f'claims release days 2020-2025: {len(X)} (COVID window {covid.sum()})')

def report(lab, a, b, Z):
    r = stats.spearmanr(a(Z), Z[b]); h = {k: round(stats.spearmanr(a(g), g[b]).correlation, 3) for k, g in Z.groupby('half')}
    return r.correlation, r.pvalue, h
res = []
for tag, Z in [('all', X), ('exCOVID', X[~covid])]:
    for lab, a, b in [('C1 s -> RTH return', lambda z: z.s, 'rth'), ('C2 |s| -> range/ATR', lambda z: z.s.abs(), 'rng')]:
        rho, p, h = report(lab, a, b, Z); res.append((lab, tag, rho, p)); print(f'{lab} [{tag}] rho {rho:+.3f} p {p:.3f} halves {h} years',
              {y: round(stats.spearmanr(a(g), g[b]).correlation, 2) for y, g in Z.groupby(Z.day.dt.year)})
# trade view of C1 (only descriptive): direction = sign of in-sample rho is NOT allowed; report tercile means instead
X['t'] = pd.qcut(X.s, 3, labels=['low', 'mid', 'high'])
print('C1 tercile RTH pts by half:\n', X.groupby(['half', 't'], observed=True).rth.agg(['mean', 'count']).round(1).unstack(0))

# C3 accumulation before payrolls
N = pd.read_csv('reports/nfp_first_print_sessions.csv', parse_dates=['day'])
rows = []
for _, n in N.iterrows():
    t = pd.Timestamp(f'{n.day.date()} 08:29', tz=NY)
    st = information_state(items, t).sort_values('first_known')
    win = st[st.first_known > t - pd.Timedelta(days=28)]
    A = 0.0
    for fk in win.first_known:
        A += surprise_at(fk)[1]
    rows.append(dict(day=n.day, A=A, k=len(win), s_nfp=n.s, rth=n.rth))
Q = pd.DataFrame(rows).sort_values('day').reset_index(drop=True); Q['half'] = np.where(Q.day.dt.year <= 2022, '2020-22', '2023-25')
qc = (Q.day >= '2020-03-01') & (Q.day <= '2020-06-30')
for tag, Z in [('all', Q), ('exCOVID', Q[~qc])]:
    r = stats.spearmanr(Z.A, Z.s_nfp)
    print(f'C3a A -> NFP surprise [{tag}] n={len(Z)} rho {r.correlation:+.3f} p {r.pvalue:.3f} halves',
          {k: round(stats.spearmanr(g.A, g.s_nfp).correlation, 3) for k, g in Z.groupby('half')})
    res.append(('C3a', tag, r.correlation, r.pvalue))
# C3b: residual surprise from an expanding, causal OLS of s_nfp on A (fitted on PRIOR releases only, min 12)
Q['resid'] = np.nan
for i in range(12, len(Q)):
    P = Q.iloc[:i]; P = P[~((P.day >= '2020-03-01') & (P.day <= '2020-06-30'))]
    if len(P) < 12: continue
    b = np.polyfit(P.A, P.s_nfp, 1); Q.loc[i, 'resid'] = Q.s_nfp[i] - np.polyval(b, Q.A[i])
Z = Q.dropna(subset=['resid']); Z = Z[~((Z.day >= '2020-03-01') & (Z.day <= '2020-06-30'))]
r1 = stats.spearmanr(Z.s_nfp, Z.rth); r2 = stats.spearmanr(Z.resid, Z.rth)
print(f'C3b same days n={len(Z)}: raw NFP surprise -> RTH rho {r1.correlation:+.3f} (p {r1.pvalue:.3f}) vs claims-residual surprise rho {r2.correlation:+.3f} (p {r2.pvalue:.3f})')
print('C3b halves raw/resid:', {k: (round(stats.spearmanr(g.s_nfp, g.rth).correlation, 3), round(stats.spearmanr(g.resid, g.rth).correlation, 3)) for k, g in Z.groupby('half')})
ps = [p for *_, p in res if True]
from statsmodels.stats.multitest import multipletests
print('Holm over the pre-registered primary (all-sample) tests:', dict(zip([f'{a}[{t}]' for a, t, _, _ in res], np.round(multipletests(ps, method='holm')[1], 3))))
X.to_csv('reports/claims_release_sessions.csv', index=False); Q.to_csv('reports/claims_pre_nfp_state.csv', index=False)
