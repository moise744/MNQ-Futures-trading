"""Earn2Trade evaluation + funded (LiveSim) simulation for owned MNQ candidate trade logs (engineering; inspected data 2020-2025).
Rules (earn2trade.com / help.earn2trade.com, fetched 2026-10-02): TCP25 target 1,750 / EOD trailing DD 1,500 / DLL 550 / $150 mo;
TCP50 & GAU50 3,000 / 2,000 / 1,100 / $170 mo; TCP100 6,000 / 3,500 / 2,200 / ~$250 mo (estimate). DLL and DD are hard fails, checked on
real-time equity (incl. open P&L) -- modelled with each trade's adverse excursion. 30% consistency: pass only when total >= target AND best day
< 30% of total. No minimum days (July 2026). 10 micros = 1 contract. Free reset on rebill -> each attempt is billed per started 21-trading-day month.
Funded: activation $139 from first withdrawal; 80% split above a buffer = DD; floor assumed to stop trailing at the starting balance (ASSUMPTION,
not confirmed by Earn2Trade's public pages); trader withdraws weekly everything above start + buffer. Horizon 250 trading days."""
import pickle, json
import numpy as np, pandas as pd
NY = 'America/New_York'
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
CAL = [pd.Timestamp(k) for k in sorted(k for k in D if 2020 <= k.year <= 2025)]
# ---- per-trade tables: date, net_pts (per contract, after 1.5 pt cost), mae_pts (<=0) ----
L = pd.read_csv('reports/mnq_caa1_filtered_LIMIT_trade_log_2020_2025.csv', parse_dates=['trade_date']); L['entry_ts'] = pd.to_datetime(L.entry_ts, utc=True).dt.tz_convert(NY)
P = {p['ts']: p for p in pickle.load(open('reports/_intraday_cache/caa1_paths.pkl', 'rb'))}
mae = []
for r in L.itertuples():
    p = P.get(r.entry_ts)
    if p is None: mae.append(np.nan); continue
    d = 1 if r.direction == 'LONG' else -1
    mae.append(min(0.0, (p['lo'][:15].min() - p['entry']) if d > 0 else (p['entry'] - p['hi'][:15].max())))
L['mae'] = mae; print('CAA1 trades', len(L), 'MAE matched', L.mae.notna().sum(), 'median MAE', L.mae.median())
L['mae'] = L.mae.fillna(L.mae.median())
CAA1 = pd.DataFrame(dict(day=L.trade_date, net=L.net_pnl_pts, mae=L.mae - 0.75))        # half of cost hits at entry
REAL_SHIFT = CAA1.net.mean() - 3.04                                                         # robustness-grid median edge (v23.41)
CAA1R = CAA1.assign(net=CAA1.net - REAL_SHIFT)
N = pd.read_csv('reports/mbo_d2n_trade_log_full_2020_2026.csv', parse_dates=['entry_date']); N = N[N.entry_date.dt.year <= 2025]
dm = []
for r in N.itertuples():
    g = D.get(r.entry_date.date()); dm.append(min(0.0, g.low.min() - r.entry) if g is not None else np.nan)
D2N = pd.DataFrame(dict(day=N.entry_date, net=N.net_pts, mae=pd.Series(dm).fillna(-60).values - 0.75))
E = pd.read_csv('reports/edlh_trade_log.csv', parse_dates=['day']); E = E[E.day.dt.year <= 2025]
EDLH = pd.DataFrame(dict(day=E.day, net=E.net_pts, mae=E.mae.clip(upper=0) - 0.75))
STRATS = {'CAA1 (backtest edge)': [CAA1], 'CAA1 (realistic edge)': [CAA1R], 'D2N': [D2N], 'EDLH': [EDLH], 'CAA1 realistic + D2N': [CAA1R, D2N]}
ACCTS = {'TCP25': (1750, 1500, 550, 150), 'GAU50 / TCP50': (3000, 2000, 1100, 170), 'TCP100': (6000, 3500, 2200, 250)}
def daily(tables, micros):
    """per calendar day: (net $, worst intraday $ relative to day start)"""
    t = pd.concat(tables).sort_values('day'); out = {}
    for d, g in t.groupby('day'):
        cum = 0.0; worst = 0.0
        for r in g.itertuples():
            worst = min(worst, cum + r.mae * 2 * micros); cum += r.net * 2 * micros
        out[d] = (cum, min(worst, cum))
    return out
def evaluate(dd_map, i0, target, ddl, dll):
    bal = 0.0; hw = 0.0; best = 0.0; n = 0
    for i in range(i0, len(CAL)):
        n += 1; pnl, worst = dd_map.get(CAL[i], (0.0, 0.0)); floor = hw - ddl
        if worst <= -dll or bal + worst <= floor: return 'fail', n, i
        bal += pnl; hw = max(hw, bal); best = max(best, pnl)
        if bal >= target and best < 0.3 * bal: return 'pass', n, i
    return 'open', n, len(CAL) - 1
def funded(dd_map, i0, ddl, dll, horizon=250):
    bal = 0.0; hw = 0.0; paid = 0.0; act = 139.0; n = 0
    for i in range(i0 + 1, min(len(CAL), i0 + 1 + horizon)):
        n += 1; pnl, worst = dd_map.get(CAL[i], (0.0, 0.0)); floor = min(0.0, hw - ddl)         # floor stops trailing at the start
        if worst <= -dll or bal + worst <= floor: return paid, n, True
        bal += pnl; hw = max(hw, bal)
        if CAL[i].weekday() == 4 and bal > ddl:                                                 # weekly withdrawal above the buffer
            x = bal - ddl; bal -= x; take = 0.8 * x
            if act: f = min(act, take); take -= f; act -= f
            paid += take
    return paid, n, False
res = {}
for sname, tabs in STRATS.items():
    for aname, (tgt, ddl, dll, fee) in ACCTS.items():
        for m in (1, 2, 3, 5, 8, 10, 15, 20, 30):
            if aname == 'TCP25' and m > 30: continue
            dmp = daily(tabs, m); outs = []
            for i0 in range(0, len(CAL) - 60, 5):                                               # start every 5th session
                st, n, iend = evaluate(dmp, i0, tgt, ddl, dll)
                if st == 'open': continue
                months = int(np.ceil(n / 21)); pay, fn, blown = funded(dmp, iend, ddl, dll) if st == 'pass' else (0.0, 0, False)
                outs.append((st == 'pass', n, months * fee, pay, fn, blown, CAL[i0].year))
            if not outs: continue
            o = pd.DataFrame(outs, columns=['passed', 'days', 'fees', 'payout', 'fdays', 'blown', 'year'])
            p = o.passed.mean(); attempts = 1 / p if p > 0 else np.inf
            fee_per_pass = o.fees.mean() * attempts if p > 0 else np.inf
            fo = o[o.passed]
            res[(sname, aname, m)] = dict(p_pass=round(p * 100, 1), days_to_pass_med=float(fo.days.median()) if len(fo) else None, days_to_fail_med=float(o[~o.passed].days.median()) if (~o.passed).any() else None,
                fee_per_pass=round(fee_per_pass) if np.isfinite(fee_per_pass) else None, funded_payout_1y=round(fo.payout.mean()) if len(fo) else None,
                funded_blown_1y=round(fo.blown.mean() * 100, 1) if len(fo) else None, funded_survival_days=float(fo.fdays.median()) if len(fo) else None,
                net_per_cycle=round(fo.payout.mean() - fee_per_pass) if len(fo) and np.isfinite(fee_per_pass) else None,
                p_pass_by_year={int(y): round(g.passed.mean() * 100) for y, g in o.groupby('year')}, n_starts=len(o))
rows = [dict(strategy=k[0], account=k[1], micros=k[2], **v) for k, v in res.items()]
df = pd.DataFrame(rows); df.to_csv('reports/earn2trade_sim_results.csv', index=False)
json.dump(rows, open('reports/earn2trade_sim_results.json', 'w'), indent=1, default=str)
pd.set_option('display.width', 250); pd.set_option('display.max_rows', 300)
print(df.drop(columns=['p_pass_by_year']).to_string(index=False))
