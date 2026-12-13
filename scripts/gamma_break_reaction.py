"""v23.11 DISCOVERY (RESEARCH_RULES.md v23 §8; STATE x EVENT x REACTION, family declared before running). OHLCV bars; 2020-2025 only.
EVENT: first 1-min close beyond the prior RTH day's high (up) or low (down), 09:35-15:00, one per side per day.
REACTION (known at t+5): ACCEPTED = the next 5 closes all stay beyond the level; REJECTED = any of the next 5 closes back
inside. (New vs v22.508/515, which tested breaks without the reaction layer.)
STATE: prior-day SqueezeMetrics GEX, rank vs prior 250 days (causal; daily value first-known after the close, used next day
via the same rule as engine.pit.daily_close_first_known). LOW = bottom tercile (dealers short gamma), HIGH = top tercile.
TRADE at the t+5 close: ACCEPTED -> continuation (break direction); REJECTED -> fade. Declared horizons 15/30/60 min
(engineering checkpoints; natural horizon reported), cost 1.5.
Pre-stated hypothesis: accepted-continuation positive in LOW gamma and <= 0 in HIGH gamma; rejected-fade positive in HIGH
gamma and <= 0 in LOW gamma (i.e. the reaction's meaning flips with the dealer-gamma state).
Screens: halves 2020-22 / 2023-25, year signs, baseline (all states), net-of-cost. Independence from CAA1 reported (CAA1 =
heavy-volume test WITHOUT a break; here the level is broken). Anything interesting -> candidate selection only."""
import pickle
import numpy as np, pandas as pd
from scipy import stats
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
G = pd.read_csv('data/external_macro/squeezemetrics_dix_gex.csv', parse_dates=['date']).set_index('date').gex
rank = G.rolling(251).apply(lambda x: (x[:-1] < x[-1]).mean(), raw=True)
def state(day):
    r = rank[rank.index < pd.Timestamp(day)]
    return r.iloc[-1] if len(r) and np.isfinite(r.iloc[-1]) else np.nan
R = []; days = sorted(D); prev = None
for d in days:
    if pd.Timestamp(d) >= pd.Timestamp('2026-01-01'): break
    g = D[d]
    if len(g) < 390: prev = g; continue
    if prev is None or abs(g.open.iloc[0] / prev.close.iloc[-1] - 1) > .015: prev = g; continue
    ph, pl = prev.high.max(), prev.low.min(); prev = g
    c = g.close.to_numpy(); T = g.index.time; st = state(d)
    for side, lvl in [(1, ph), (-1, pl)]:
        for i in range(5, len(c) - 66):
            if T[i] < pd.Timestamp('09:35').time() or T[i] > pd.Timestamp('15:00').time(): continue
            if (side > 0 and c[i] > lvl) or (side < 0 and c[i] < lvl):
                nxt = c[i + 1:i + 6]; accepted = bool(np.all(nxt > lvl) if side > 0 else np.all(nxt < lvl))
                dirn = side if accepted else -side; e = i + 5
                R.append(dict(day=pd.Timestamp(d), side=side, accepted=accepted, gex=st, **{f'h{h}': dirn * (c[e + h] - c[e]) - 1.5 for h in (15, 30, 60)}))
                break
X = pd.DataFrame(R).dropna(subset=['gex']); X['half'] = np.where(X.day.dt.year <= 2022, '2020-22', '2023-25')
X['state'] = pd.cut(X.gex, [-.01, 1 / 3, 2 / 3, 1.01], labels=['LOW gamma', 'MID', 'HIGH gamma'])
print('events', len(X), '| accepted share', round(X.accepted.mean(), 2))
for acc, lab in [(True, 'ACCEPTED -> continuation'), (False, 'REJECTED -> fade')]:
    print(f'\n== {lab}')
    for h in (15, 30, 60):
        row = []
        for s, g in X[X.accepted == acc].groupby('state', observed=True):
            hh = {k: gg[f'h{h}'].mean() for k, gg in g.groupby('half')}
            row.append(f'{s}: {g[f"h{h}"].mean():+5.2f} (n{len(g)}, p{stats.ttest_1samp(g[f"h{h}"], 0).pvalue:.2f}; {hh.get("2020-22", np.nan):+.1f}/{hh.get("2023-25", np.nan):+.1f})')
        allx = X[X.accepted == acc][f'h{h}']
        print(f'  {h:2d}m | all {allx.mean():+5.2f} | ' + ' | '.join(row))
for acc in (True, False):
    sub = X[X.accepted == acc]; d_ = sub[sub.state == 'LOW gamma'].h30.mean() - sub[sub.state == 'HIGH gamma'].h30.mean()
    print(f'\n{"accepted" if acc else "rejected"} 30m LOW-minus-HIGH gamma = {d_:+.2f}; by year:',
          {y: round(g[g.state == 'LOW gamma'].h30.mean() - g[g.state == 'HIGH gamma'].h30.mean(), 1) for y, g in sub.groupby(sub.day.dt.year)})
X.to_csv('reports/gamma_break_reaction_events.csv', index=False)
