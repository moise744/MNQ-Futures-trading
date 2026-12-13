"""v23.15 -- first RESEARCH_RULES.md §5.1 test (pre-registered here BEFORE running; discovery layer; MNQ 2020-2025 only, S2 sealed).
Data: Atlanta Fed GDPNow archive (data/prerelease/gdpnow/GDPTrackingModelDataAndForecasts.xlsx, sheet TrackingArchives,
retrieved 2026-09-30). Items built for engine.pit.information_state:
  - NOWCAST item per forecast date: value = 'GDP Nowcast'; first_known = forecast date 16:15 ET (conservative: the archive
    has dates, not times; updates usually post earlier in the day) -> usable from the NEXT RTH session.
  - ADVANCE-ESTIMATE item per quarter: value = BEA advance estimate; first_known = its publication date 08:30 ET
    (the archive column sits beside earlier nowcast rows; it is NEVER back-filled into earlier states).
State at each MNQ session open (information_state at 09:29 ET): latest nowcast for the current quarter and its revision
(latest minus the previous nowcast for the same quarter).
Declared family (fixed now):
  S1 (magnitude / state detection): |revision| tercile -> next RTH session range / ATR20 (Question A only).
  S2 (direction, two-sided -- good growth news can be good or bad for MNQ via rates): sign(revision) -> RTH open->close.
  S3 (release surprise): on BEA advance-release days, surprise = advance - last nowcast known before 08:30 -> sign vs that
      day's RTH open->close. Pre-flagged UNDERPOWERED (~24 events in 2020-2025).
Screens: halves 2020-22 / 2023-25, HAC for the daily regressions, baseline = unconditional. Anything interesting ->
candidate selection only."""
import sys, pickle
sys.path.insert(0, '.')
import numpy as np, pandas as pd, statsmodels.api as sm
from scipy import stats
from engine.pit import information_state
NY = 'America/New_York'
A = pd.read_excel('data/prerelease/gdpnow/GDPTrackingModelDataAndForecasts.xlsx', sheet_name='TrackingArchives')
A = A.rename(columns={'Forecast Date': 'fdate', 'Quarter being forecasted': 'qtr', 'GDP Nowcast': 'now',
                      'Advance Estimate From BEA': 'adv', 'Publication Date of Advance Estimate': 'advdate'})
A['fdate'] = pd.to_datetime(A.fdate); A['qtr'] = pd.to_datetime(A.qtr)
now = A[['fdate', 'qtr', 'now']].dropna().assign(source='GDPNow', status='nowcast')
now['first_known'] = (now.fdate.dt.strftime('%Y-%m-%d') + ' 16:15').pipe(pd.to_datetime).dt.tz_localize(NY)
adv = A[['qtr', 'adv', 'advdate']].dropna().drop_duplicates('qtr').assign(source='BEA_advance', status='first_print')
adv['first_known'] = (pd.to_datetime(adv.advdate).dt.strftime('%Y-%m-%d') + ' 08:30').pipe(pd.to_datetime).dt.tz_localize(NY)
items = pd.concat([now.rename(columns={'now': 'value', 'qtr': 'period'})[['source', 'period', 'value', 'status', 'first_known']],
                   adv.rename(columns={'adv': 'value', 'qtr': 'period'})[['source', 'period', 'value', 'status', 'first_known']]]).reset_index(drop=True)
items.to_csv('data/prerelease/gdpnow/gdpnow_items.csv', index=False)
print('items:', len(items), '| nowcasts', (items.source == 'GDPNow').sum(), '| advance estimates', (items.source == 'BEA_advance').sum(),
      '| nowcast range', now.fdate.min().date(), now.fdate.max().date())
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); rng = []; R = []; prev = None
nw = items[items.source == 'GDPNow'].copy(); nw['fk'] = pd.to_datetime(nw.first_known, utc=True)
for d in sorted(D):
    g = D[d]
    rng.append(g.high.max() - g.low.min())
    if pd.Timestamp(d) >= pd.Timestamp('2026-01-01'): break
    if len(g) < 390 or len(rng) < 21: prev = g; continue
    if prev is not None and abs(g.open.iloc[0] / prev.close.iloc[-1] - 1) > .015: prev = g; continue
    prev = g
    t = pd.Timestamp(f'{d} 09:29', tz=NY)
    st = information_state(nw, t)
    if len(st) < 2: continue
    cur = st.period.max(); q = st[st.period == cur].sort_values('first_known')
    if len(q) < 2: continue
    R.append(dict(day=pd.Timestamp(d), rev=q.value.iloc[-1] - q.value.iloc[-2], age=(t - q.first_known.iloc[-1]).days,
                  rng_atr=(g.high.max() - g.low.min()) / np.mean(rng[-21:-1]), rth=g.close.iloc[-1] - g.open.iloc[0]))
X = pd.DataFrame(R); X['half'] = np.where(X.day.dt.year <= 2022, '2020-22', '2023-25')
Xf = X[X.age <= 1].copy()   # sessions where the latest revision is FRESH (posted the previous day)
print('sessions with state', len(X), '| with a fresh revision (posted previous day)', len(Xf))
Xf['absq'] = pd.qcut(Xf.rev.abs().rank(method='first'), 3, labels=['small', 'mid', 'large'])
print('\n== S1 |revision| -> next-session range/ATR (magnitude only)')
for q, g in Xf.groupby('absq', observed=True): print(f'  {q:6s} n={len(g):3d} range/ATR {g.rng_atr.mean():.3f} | halves', {h: round(gg.rng_atr.mean(), 3) for h, gg in g.groupby('half')})
m = sm.OLS(Xf.rng_atr, sm.add_constant(Xf.rev.abs())).fit(cov_type='HAC', cov_kwds={'maxlags': 5}); print(f'  HAC slope {m.params.iloc[1]:+.3f} p {m.pvalues.iloc[1]:.3f} | baseline all sessions range/ATR {X.rng_atr.mean():.3f}')
print('\n== S2 sign(revision) -> RTH open->close (gross pts, two-sided)')
for s, g in Xf[Xf.rev != 0].groupby(np.sign(Xf.rev)):
    print(f'  {"UP  " if s > 0 else "DOWN"} n={len(g):3d} mean {g.rth.mean():+6.2f} (p {stats.ttest_1samp(g.rth, 0).pvalue:.3f}) | halves', {h: round(gg.rth.mean(), 2) for h, gg in g.groupby('half')})
m2 = sm.OLS(Xf.rth, sm.add_constant(Xf.rev)).fit(cov_type='HAC', cov_kwds={'maxlags': 5}); print(f'  HAC slope rth~rev {m2.params.iloc[1]:+.2f} p {m2.pvalues.iloc[1]:.3f} | baseline all sessions {X.rth.mean():+.2f}')
print('\n== S3 BEA advance-release days: surprise vs last nowcast known before 08:30 (UNDERPOWERED by design)')
S = []
for _, a in items[items.source == 'BEA_advance'].iterrows():
    day = a.first_known.tz_convert(NY).date()
    if not (pd.Timestamp('2020-01-01').date() <= day < pd.Timestamp('2026-01-01').date()) or day not in D: continue
    st = information_state(nw, a.first_known - pd.Timedelta(minutes=1)); q = st[st.period == a.period]
    if not len(q): continue
    g = D[day]; S.append(dict(day=day, surprise=a.value - q.sort_values('first_known').value.iloc[-1], rth=g.close.iloc[-1] - g.open.iloc[0]))
S = pd.DataFrame(S)
if len(S) > 3:
    r = stats.spearmanr(S.surprise, S.rth); print(f'  n={len(S)} | Spearman(surprise, RTH return) {r.correlation:+.3f} (p {r.pvalue:.3f}) | mean RTH on positive-surprise days {S[S.surprise > 0].rth.mean():+.1f} vs negative {S[S.surprise < 0].rth.mean():+.1f}')
X.to_csv('reports/gdpnow_state_sessions.csv', index=False)
