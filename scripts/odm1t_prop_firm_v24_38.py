"""v24.38 (owner 2026-11-27: "let's use prop firm to see here: ODM1-T"). Descriptive engineering, frozen rules, Databento MNQ only.
Rules (2026 third-party summaries, consistent across sources; Topstep/Apex/MyFundedFutures 50K): target +$3,000; $2,000 end-of-day
trailing max loss that stops trailing at the start balance (also breached intraday: each trade's worst point = -1R x micros);
consistency: pass needs best day <= 55% of total profit. Funded: the same $2,000 trailing floor (locks at start), 90% split,
withdraw at each month-end everything above start + $2,000, 12 months. Fees: A = $49/month during the evaluation + $149 activation
(Topstep standard); C = $150 one-time (one-time-fee firm type). Trades re-scaled to today's price (29,649): $ per micro = R x 1R$,
1R$ = k x ADR20 x 29,649 x $2 / 1e4. Bootstrap of whole weeks 2020-07 -> 2026-05 (all sessions), 4,000 paths per cell."""
import pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from odm1t_levers import sim, net_bp, E0, END
from odm1t_mid_tier import tiers
from engine.ml import data
from two_era_rule_library import to_sessions
PX = 29649.0; rng = np.random.default_rng(2438)


def tadd(t):
    o, h, l, c = t['a']; d = t['dir']; ep = o[E0]
    O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
    R = 0.25 * t['adr'] / 1e4 * ep; e0 = O[E0]; stop = e0 - R; best = e0; u2 = None; pend = False
    for i in range(E0, END + 1):
        if pend: u2 = O[i]; pend = False
        if L[i] <= stop: return min(O[i], stop), u2, R, e0
        best = max(best, C[i]); stop = max(stop, best - R)
        if u2 is None and not pend and C[i] >= e0 + R and i < END: pend = True
    return C[END], u2, R, e0


def k15(t):
    o, h, l, c = t['a']; d = t['dir']
    O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
    R = 0.15 * t['adr'] / 1e4 * o[E0]; e0 = O[E0]; stop = e0 - R
    for i in range(E0, END + 1):
        if L[i] <= stop: return [(e0, min(O[i], stop))]
    return [(e0, C[END])]


S = dict(data.sessions()['B'])
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
S.update(to_sessions(pd.concat([g for k, g in D.items() if k.year == 2026]).sort_index(), ['open', 'high', 'low', 'close']))
days = pd.DatetimeIndex(sorted(pd.Timestamp(k) for k in S)); days = days[days >= '2020-07-01']
rows = []
for t in tiers(S, 'B'):
    if t['tier'] != 'TOP': continue
    r1 = net_bp(t, sim(t)) / (0.25 * t['adr'])
    x, u2, R, e0 = tadd(t); cost = 1.5
    ra = (x - e0 - cost) / R + (((x - u2 - cost) / R) if u2 is not None else 0.0)
    rk = net_bp(t, k15(t)) / (0.15 * t['adr'])
    R1 = 0.25 * t['adr'] / 1e4 * PX * 2
    rows.append(dict(day=pd.Timestamp(t['day']), R1usd=R1, ODM1T=r1, TADD=ra, K015=rk, nu=1 + (u2 is not None)))
T = pd.DataFrame(rows).set_index('day')
assert abs(T.loc[:'2025', 'ODM1T'].mean() - 0.1355) < 5e-4
print(f"trades {len(T)} ({T.index.min():%Y-%m} -> {T.index.max():%Y-%m}); 1R per micro at today's price: median ${T.R1usd.median():.0f}, p90 ${T.R1usd.quantile(.9):.0f}")
wk = days.to_period('W'); weeks = [days[wk == w] for w in wk.unique()]


def daily_arrays(var, micros, hc):
    k = 0.15 / 0.25 if var == 'K015' else 1.0
    r1 = T.R1usd * k
    R = T[var] - hc * (T.nu if var == 'TADD' else 1)
    pnl = micros * R * r1; worst = np.minimum(-micros * r1, pnl)
    return pnl, worst


def path(pnl, worst):
    seq = []
    while len(seq) < 900:
        for dd in weeks[rng.integers(len(weeks))]: seq.append(dd)
    return seq


def sim_cell(var, micros, hc, n=4000):
    pnl, worst = daily_arrays(var, micros, hc); P, W = pnl.to_dict(), worst.to_dict()
    out = []
    for _ in range(n):
        seq = path(pnl, worst); bal = hw = best = 0.0; i = 0; passed = False
        while i < 500:
            dd = seq[i]; i += 1
            if dd in P:
                if bal + W[dd] <= max(hw - 2000, -2000) if hw - 2000 < 0 else bal + W[dd] <= 0: break
                bal += P[dd]; best = max(best, P[dd])
                hw = max(hw, bal)
                if bal >= 3000 and best <= 0.55 * bal: passed = True; break
        ev_days = i
        if not passed:
            out.append((0, ev_days, 0.0)); continue
        # funded: 250 sessions
        bal = hw = 0.0; paid = 0.0; floor = -2000.0
        for j in range(i, i + 250):
            dd = seq[j]
            if dd in P:
                if bal + W[dd] <= floor: bal = None; break
                bal += P[dd]; hw = max(hw, bal); floor = min(max(floor, hw - 2000), 0.0)
            if (j - i) % 21 == 20 and bal > 2000:
                paid += 0.9 * (bal - 2000); bal = 2000.0
        out.append((1, ev_days, paid))
    o = np.array(out); ps = o[:, 0].mean(); months = o[:, 1] / 21
    feeA = 49 * np.ceil(np.maximum(months, 1)) + 149 * o[:, 0]; feeC = 150.0
    return dict(var=var, micros=micros, edge='realistic' if hc else 'backtest', P_pass=ps, months_to_pass=np.median(months[o[:, 0] == 1]) if ps else np.nan,
                payout_if_pass=o[o[:, 0] == 1, 2].mean() if ps else 0, EV_A=(0.9 * 0 + o[:, 2] - feeA).mean(), EV_C=(o[:, 2] - feeC).mean())


res = [sim_cell(v, m, hc) for v in ('ODM1T', 'TADD', 'K015') for m in (1, 2, 3, 4, 5) for hc in (0.0, 0.06)]
R = pd.DataFrame(res); pd.set_option('display.width', 220)
print(R.round(2).to_string(index=False))
R.to_csv('reports/odm1t_prop_firm_v24_38.csv', index=False)
