"""Event-timed scalps on MNQ (v22.510) -- the minute-scale reaction to scheduled events (earlier work only looked at
day-scale horizons: CPI/NFP gap v22.45, pre/post-FOMC drift, mega-cap earnings spillover 1-5 days).

Pre-registered family (fixed before any result). For each event: initial reaction R = close(end of reaction window)
- close(the minute before the event); trade in the CONTINUATION direction of R from the end of the reaction window to
the horizon end (one test per row on signed gross; the fade is the mirror). Cost 1.5 pt (news spreads are wider:
2.5 pt shown as a sensitivity). 24h minute bars (Databento 2020-2025, MBO-reconstructed Jan-May 2026).
  E1  08:30 high-importance US release days: R 08:29->08:31 close, trade 08:31->08:45
  E2  same, trade 08:31->09:29 (to the RTH open)
  E3  10:00 high-importance releases (ISM, JOLTS, CB confidence, home sales): R 09:59->10:01, trade 10:01->10:15
  E4  FOMC decision 14:00: R 13:59->14:04, trade 14:04->14:29 (before the press conference)
  E5  FOMC press conference: R 14:29->14:39, trade 14:39->15:29
  E6  closing window, every RTH day: R 15:29->15:49, trade 15:49->15:59 (MOC imbalance published 15:50)
  E7  mega-cap AMC earnings (AAPL/AMZN/GOOGL/META/MSFT): R 15:59->16:10, trade 16:10->16:54 (changed from 16:19 before results: pre-mid-2021 16:15-16:30 halt)
  E1b/E3b/E4b: 'big reaction' subsets -- |R| above the median |R| of all PRIOR events of that type (causal, >=10 prior).
Calendar: data/econ_calendar/Economic_calendar_US.csv (2020-2024; times are ET+5h). FOMC dates 2020-2025 (scheduled only)
from scripts/mnq_pre_fomc_drift_evidence_gathering.py. DEV 2020-22, VAL 2023-25 (E1-E3 end 2024; E7 ends 2023, so
E7 uses DEV 2020-21 / VAL 2022-23). Survival: same sign and p<.05 in both blocks, net-positive both; Holm over the family.
"""
import sys, pickle, re
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, '.')
from scripts.wsgta_method_backtest import load

COST = 1.5
data = load(); M = pd.concat([data['old'], data['new']]); M = M[~M.index.duplicated()].sort_index()
C = M.close


def px(day, hhmm):
    t = pd.Timestamp(f'{day} {hhmm}', tz='America/New_York')
    v = C.get(t)
    return float(v) if v is not None else np.nan


def ev_days(names, et_time):
    c = pd.read_csv('data/econ_calendar/Economic_calendar_US.csv')
    c['d'] = pd.to_datetime(c.date, format='%d/%m/%Y', errors='coerce')
    c['base'] = c.event.str.replace(r'\s*\(.*\)', '', regex=True).str.strip()
    h = c[(c.importance == 'high') & (c.d >= '2020-01-01')]
    t_cal = (pd.Timestamp('2000-01-01 ' + et_time) + pd.Timedelta(hours=5)).strftime('%H:%M')
    h = h[h.time == t_cal] if names is None else h[h.base.isin(names) & (h.time == t_cal)]
    return sorted(set(h.d.dt.date))


src = open('scripts/mnq_pre_fomc_drift_evidence_gathering.py', encoding='utf-8').read()
FOMC = sorted(pd.to_datetime(re.findall(r'"(20\d\d-\d\d-\d\d)"', src.split('FOMC_DATES = [')[1].split(']')[0])).date)
FOMC += list(pd.to_datetime(['2025-10-29', '2025-12-10', '2026-01-28', '2026-03-18', '2026-04-29']).date)  # Fed calendar
EARN = []
for tk in ['aapl', 'amzn', 'googl', 'meta', 'msft']:
    e = pd.read_csv(f'data/megacap_earnings/{tk}_earnings_dates.csv'); EARN += list(pd.to_datetime(e[e.timing == 'AMC'].date).dt.date)
EARN = sorted(set(EARN))
RTH_DAYS = sorted(set(M[(M.index.time >= pd.Timestamp('09:30').time())].index.date))

SPEC = {
    'E1 08:30 releases -> 08:45': (ev_days(None, '08:30'), '08:29', '08:31', '08:45'),
    'E2 08:30 releases -> 09:29': (ev_days(None, '08:30'), '08:29', '08:31', '09:29'),
    'E3 10:00 releases -> 10:15': (ev_days(['ISM Manufacturing PMI', 'ISM Non-Manufacturing PMI', 'JOLTS Job Openings', 'CB Consumer Confidence', 'New Home Sales', 'Existing Home Sales'], '10:00'), '09:59', '10:01', '10:15'),
    'E4 FOMC 14:00 -> 14:29': (FOMC, '13:59', '14:04', '14:29'),
    'E5 FOMC presser -> 15:29': (FOMC, '14:29', '14:39', '15:29'),
    'E6 close 15:49 -> 15:59': (RTH_DAYS, '15:29', '15:49', '15:59'),
    'E7 megacap AMC -> 16:54': (EARN, '15:59', '16:10', '16:54'),  # 16:10 not 16:19: pre-mid-2021 CME halt 16:15-16:30
}
rows = []
for name, (days, t0, t1, t2) in SPEC.items():
    prior = []
    for d in days:
        a, b, e = px(d, t0), px(d, t1), px(d, t2)
        if not (np.isfinite(a) and np.isfinite(b) and np.isfinite(e)) or b == a: continue
        R = b - a; big = len(prior) >= 10 and abs(R) > np.median(prior); prior.append(abs(R))
        rows.append(dict(test=name, day=d, R=R, cont=np.sign(R) * (e - b), big=big))
T = pd.DataFrame(rows); T['day'] = pd.to_datetime(T.day)
big = T[T.big & T.test.str[:2].isin(['E1', 'E3', 'E4'])].copy(); big['test'] = big.test.str.replace(r'^(E\d)', r'\1b', regex=True)
T = pd.concat([T, big])


def blk(r):
    y = r.day.year
    if r.test.startswith('E7'): return 'DEV' if y <= 2021 else 'VAL'
    return 'DEV' if y <= 2022 else ('VAL' if y <= 2025 else 'F26')


T['blk'] = T.apply(blk, axis=1); out = []
for name, g in T.groupby('test'):
    r = {'test': name}
    for b in ['DEV', 'VAL', 'F26']:
        x = g[g.blk == b].cont; r[f'{b}_n'] = len(x); r[f'{b}_cont'] = x.mean() if len(x) else np.nan
        r[f'{b}_p'] = stats.ttest_1samp(x, 0).pvalue if len(x) > 2 else np.nan
    pool = g[g.blk.isin(['DEV', 'VAL'])].cont; side = np.sign(pool.mean()); r['side'] = 'cont' if side > 0 else 'fade'
    r['pool_p'] = stats.ttest_1samp(pool, 0).pvalue
    for b in ['DEV', 'VAL']:
        x = side * g[g.blk == b].cont; r[f'{b}_net'] = (x - COST).mean(); r[f'{b}_net25'] = (x - 2.5).mean(); r[f'{b}_win'] = (x > COST).mean()
    r['SURVIVES'] = bool(np.sign(r['DEV_cont']) == np.sign(r['VAL_cont']) and r['DEV_p'] < .05 and r['VAL_p'] < .05 and r['DEV_net'] > 0 and r['VAL_net'] > 0)
    out.append(r)
O = pd.DataFrame(out); m = len(O); order = O.pool_p.argsort().to_numpy(); holm = np.empty(m); run = 0
for k, i in enumerate(order): run = max(run, min(1, (m - k) * O.pool_p.iloc[i])); holm[i] = run
O['holm'] = holm
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)
print(O[['test', 'side', 'DEV_n', 'DEV_cont', 'DEV_p', 'VAL_n', 'VAL_cont', 'VAL_p', 'DEV_net', 'VAL_net', 'DEV_net25', 'VAL_net25', 'DEV_win', 'VAL_win', 'F26_n', 'F26_cont', 'holm', 'SURVIVES']].round(3).to_string(index=False))
O.to_csv('reports/event_scalp_family_summary.csv', index=False); T.to_csv('reports/event_scalp_family_trades.csv', index=False)
print('FOMC dates', len(FOMC), FOMC[0], FOMC[-1], '| earnings days', len(EARN))
