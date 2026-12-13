"""v23.138 per reports/PREREG_ODM1T_STUDY_V23_138.md. Frozen ODM1-T 1R; descriptive study and second-resolution realism check."""
import os, pickle, sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load, to_sessions
from odm1t_levers import entries, sim, net_bp, E0, END
NY = 'America/New_York'


def bar_trades(T):
    rows = []
    for t in T:
        legs = sim(t); o, h, l, c = t['a']; d = t['dir']
        O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
        R = 0.25 * t['adr'] / 1e4 * o[E0]; e0 = O[E0]; stop = e0 - R; best = e0; ex = END
        for i in range(E0, END + 1):
            if L[i] <= stop: ex = i; break
            best = max(best, C[i]); stop = max(stop, best - R)
        rows.append(dict(day=t['day'], era=t['era'], net=net_bp(t, legs), mins=ex - E0 + 1, closed=(ex == END and not (L[END] <= stop)), dir=d, adr=t['adr']))
    return pd.DataFrame(rows)


def concentration(g, label):
    x = np.sort(g.net.values)[::-1]; tot = x.sum(); n = len(x)
    eq = g.net.cumsum().values; peak = np.maximum.accumulate(eq); under = eq < peak - 1e-9
    longest = cur = 0; start = None; longest_days = 0
    days = g.day.values
    for i, u in enumerate(under):
        if u:
            cur += 1
            if start is None: start = i
            if cur > longest: longest = cur; longest_days = (pd.Timestamp(days[i]) - pd.Timestamp(days[start])).days
        else: cur = 0; start = None
    print(f"S1 {label}: trades {n}, total {tot:.0f} bp | top 5% of trades = {x[:max(1, n // 20)].sum() / tot:.0%} of total, top 10% = {x[:max(1, n // 10)].sum() / tot:.0%}"
          f" | mean {x.mean():+.2f}, without best 5 {x[5:].mean():+.2f}, without best 10 {x[10:].mean():+.2f} | longest under water {longest} trades (~{longest_days} days)")


def anatomy(g, label):
    b = pd.cut(g.mins, [0, 10, 30, 120, 384, 10000], labels=['stop <=10m', '10-30m', '30-120m', '>120m (stop/trail)', 'held to 15:59'])
    b = b.astype(str).where(~g.closed, 'held to 15:59')
    s = g.groupby(b).net.agg(['size', 'mean', lambda v: (v > 0).mean(), 'sum'])
    s.columns = ['n', 'mean_bp', 'win', 'sum_bp']; s['share_of_total'] = s.sum_bp / g.net.sum()
    print(f"S2 {label}:"); print(s.round(2).to_string())


def sec_sim(day, d, R_bp, delay, next_fill):
    f = f"reports/_mbo_cache/sec_panel/{day.strftime('%Y-%m-%d')}.parquet"
    if not os.path.exists(f): return None
    P = pd.read_parquet(f); lp = P.lp.values; n = P.n.values
    t0 = 5 * 60 + delay
    k = t0
    while k < len(lp) and n[k] == 0: k += 1                     # first second with a trade at or after 09:35:00 + delay
    if k >= len(lp) or np.isnan(lp[k]): return None
    s = lp * d; e0 = s[k]; R = R_bp / 1e4 * lp[k]; stop = e0 - R; best = e0
    for j in range(k, len(s)):
        if s[j] <= stop:
            x = s[min(j + 1, len(s) - 1)] if next_fill else s[j]
            return (x - e0) / lp[k] * 1e4 - 1.5 / lp[k] * 1e4
        if (j + 1) % 60 == 0 and j > k:                         # end of a minute: update the best close and the trail
            best = max(best, s[j]); stop = max(stop, best - R)
    return (s[-1] - e0) / lp[k] * 1e4 - 1.5 / lp[k] * 1e4


def main():
    A, B = load(); TA, _ = entries(A, 'A'); TB, _ = entries(B, 'B')
    D = bar_trades(TA + TB)
    print(f"boundary: bar engine A {D[D.era == 'A'].net.mean():+.2f} / B {D[D.era == 'B'].net.mean():+.2f} bp (ODM1-T 1R +4.55 / +4.59)")
    for era, lab in (('A', '2012-19 CFD'), ('B', '2020-25 MNQ')):
        concentration(D[D.era == era], lab); anatomy(D[D.era == era], lab)
    # S3 / S4 second-resolution, 2020
    g20 = D[(D.era == 'B') & (D.day.dt.year == 2020)]
    res = {'bar 1-min': g20.net.values}
    for name, delay, nf in (('sec fill at trigger', 0, False), ('sec fill next second', 0, True)):
        res[name] = np.array([sec_sim(r.day, r.dir, 0.25 * r.adr, delay, nf) for r in g20.itertuples()], dtype=float)
    ok = ~np.isnan(res['sec fill next second'])
    print(f"\nS3 2020 ({ok.sum()} of {len(g20)} trades with a second panel): bar 1-min {res['bar 1-min'][ok].mean():+.2f} bp | seconds, fill at trigger {np.nanmean(res['sec fill at trigger'][ok]):+.2f}"
          f" | seconds, fill next second {np.nanmean(res['sec fill next second'][ok]):+.2f} | gap {np.nanmean(res['sec fill next second'][ok]) - res['bar 1-min'][ok].mean():+.2f} bp"
          f" -> {'REALISTIC' if abs(np.nanmean(res['sec fill next second'][ok]) - res['bar 1-min'][ok].mean()) <= 2 else 'FLAG: 1-minute results optimistic'}")
    print('S4 entry delay (seconds, fill next second):', {dl: round(float(np.nanmean(np.array([sec_sim(r.day, r.dir, 0.25 * r.adr, dl, True) for r in g20.itertuples()], dtype=float))), 2) for dl in (0, 1, 5, 15, 30, 60)})
    # S5 2026 equal-risk
    M = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))
    X = pd.concat([M['old'][M['old'].index >= '2025-01-01'], M['new']]); X = X[~X.index.duplicated()].sort_index()
    R6 = X.between_time('09:30', '15:59'); R6 = R6[R6.index.dayofweek < 5]
    S6 = to_sessions(R6, ['open', 'high', 'low', 'close'])
    T6 = [t for t in entries(S6, 'B')[0] if t['day'] >= pd.Timestamp('2026-01-01') and not (pd.Timestamp('2026-03-10') <= t['day'] <= pd.Timestamp('2026-03-20'))]
    z = pd.DataFrame([dict(bp=net_bp(t, sim(t)), Rb=0.25 * t['adr']) for t in T6]); z['R'] = z.bp / z.Rb
    print(f"S5 2026 Jan-May: {len(z)} trades | 1 contract mean {z.bp.mean():+.2f} bp, Sharpe {z.bp.mean() / z.bp.std():.3f} | equal-risk mean {z.R.mean():+.3f} R, Sharpe {z.R.mean() / z.R.std():.3f}")


if __name__ == '__main__':
    main()
