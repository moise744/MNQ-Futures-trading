"""Full statistics for CAA1 variants (owner request): 20/40, 30/60, 40/80 pt brackets (15-minute time stop) and the frozen
15-minute no-stop rule. Same path data and fill assumptions as scripts/caa1_owner_risk_rule.py. Per 1 MNQ micro ($2/pt) and
scaled to a $4 risk per trade (stop = $4, e.g. on a ~$0.10/pt CFD; frozen rule scaled by its 90th-percentile loss)."""
import pickle, json
import numpy as np, pandas as pd
P = pickle.load(open('reports/_intraday_cache/caa1_paths.pkl', 'rb')); COST = 1.5
def bracket(p, S, T, mb=15):
    d, e = p['d'], p['entry']; stop, tgt = e - d * S, e + d * T
    for i in range(mb):
        hi, lo = p['hi'][i], p['lo'][i]
        if (d > 0 and lo <= stop) or (d < 0 and hi >= stop): return -S - COST, 'stop'
        if (d > 0 and hi >= tgt) or (d < 0 and lo <= tgt): return T - COST, 'target'
    return d * (p['cl'][mb - 1] - e) - COST, 'time'
V = {'20/40 pt (risk $40/micro)': lambda p: bracket(p, 20, 40), '30/60 pt (risk $60/micro)': lambda p: bracket(p, 30, 60),
     '40/80 pt (risk $80/micro)': lambda p: bracket(p, 40, 80), 'Frozen 15 min, no stop': lambda p: (p['d'] * (p['cl'][14] - p['entry']) - COST, 'time')}
STOP = {'20/40 pt (risk $40/micro)': 20, '30/60 pt (risk $60/micro)': 30, '40/80 pt (risk $80/micro)': 40}
out, md = {}, ['# CAA1 under the owner risk rule: full statistics (2020-2025, 449 signals; descriptive, backtest; fills assumed at the signal price)\n']
rng = np.random.default_rng(5)
for name, f in V.items():
    r = [f(p) + (pd.Timestamp(p['date']),) for p in P]
    T = pd.DataFrame(r, columns=['pts', 'why', 'day']); T['usd'] = T.pts * 2
    u = T.usd; w, l = u[u > 0], u[u <= 0]; eq = u.cumsum(); dd = (eq - eq.cummax()).min()
    streak = max((len(list(g)) for k, g in __import__('itertools').groupby(u <= 0) if k), default=0)
    mo = T.groupby(T.day.dt.to_period('M')).usd.sum(); wk = T.groupby(T.day.dt.to_period('W')).usd.sum(); yr = T.groupby(T.day.dt.year).agg(trades=('usd', 'size'), net=('usd', 'sum'), win=('usd', lambda x: (x > 0).mean()))
    risk = STOP.get(name, None); unit = 4 / (risk * 2) if risk else 4 / abs(np.percentile(l, 10))   # $ per $4 risk scaling
    # Monte Carlo: $300 account, $4 risk per trade, 52 weeks of bootstrapped real weeks
    weeks = [g.usd.values * unit for _, g in T.groupby(T.day.dt.to_period('W'))]; ends = []
    for _ in range(10000):
        eqm = 300.0
        for i in rng.integers(0, len(weeks), 52): eqm += weeks[i].sum()
        ends.append(eqm)
    ends = np.array(ends)
    s = dict(trades=len(T), win_rate=f"{(u > 0).mean():.0%}", avg_win=round(w.mean(), 2), avg_loss=round(l.mean(), 2), profit_factor=round(w.sum() / -l.sum(), 2),
             mean_trade=round(u.mean(), 2), median_trade=round(u.median(), 2), best=round(u.max(), 0), worst=round(u.min(), 0), total=round(u.sum(), 0), max_drawdown=round(dd, 0),
             longest_losing_streak=streak, exits=T.why.value_counts(normalize=True).round(2).to_dict(), months_profitable=f"{(mo > 0).mean():.0%} of {len(mo)}", best_month=round(mo.max(), 0),
             worst_month=round(mo.min(), 0), weeks_profitable=f"{(wk > 0).mean():.0%} of {len(wk)}", worst_week=round(wk.min(), 0),
             halves={'2020-22': round(u[T.day.dt.year <= 2022].mean(), 2), '2023-25': round(u[T.day.dt.year > 2022].mean(), 2)},
             per_4usd_risk_mean=round(u.mean() * unit, 2), per_4usd_risk_year=round(u.sum() * unit / 6, 0),
             mc_300_account=dict(median_end=round(np.median(ends), 0), p5=round(np.percentile(ends, 5), 0), p95=round(np.percentile(ends, 95), 0), p_loss=f"{(ends < 300).mean():.0%}"))
    out[name] = s
    md += [f'\n## {name}\n', '| Measure | Value |', '|---|---|'] + [f'| {k} | {v} |' for k, v in s.items()]
    md += ['\n| Year | Trades | Net $ (1 micro) | Win rate |', '|---|---|---|---|'] + [f'| {y} | {r_.trades} | {r_.net:+.0f} | {r_.win:.0%} |' for y, r_ in yr.iterrows()]
open('reports/CAA1_OWNER_RISK_RULE_FULL_STATS.md', 'w', encoding='utf-8').write('\n'.join(md)); json.dump(out, open('reports/caa1_owner_risk_full_stats.json', 'w'), indent=1, default=str)
for k, v in out.items():
    print('\n==', k); [print(f'  {a}: {b}') for a, b in v.items()]
