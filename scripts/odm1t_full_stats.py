"""ODM1-T full statistics for the results site (descriptive engineering; rules frozen in v23.132; no selection here).
Variants: ODM1 = frozen (no stop); ODM1-T 1R and ODM1-T 1.5R = chandelier trail. Era A CFD 2012-19 (bp only),
era B MNQ 2020-25 (bp and $ per micro), 2026 Jan-May MNQ (descriptive fresh data; roll window 2026-03-10..20 excluded;
the ODM1 family's S2 was already opened by v22.503, so this is not a sealed confirmation). Writes reports/odm1t_site_data.json."""
import json, pickle, sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load, to_sessions
E0, END = 5, 389


def entries(S, era, start=None):
    days = sorted(S); ms, rng = [], []
    for d in days:
        o, h, l, c = S[d]; ms.append((c[4] / o[0] - 1) * 1e4); rng.append((h.max() - l.min()) / o[0] * 1e4)
    cut = pd.Series(np.abs(ms)).shift(1).rolling(250, min_periods=120).quantile(2 / 3).values
    adr = pd.Series(rng).shift(1).rolling(20, min_periods=20).median().values
    out = []
    for d, m, q, r in zip(days, ms, cut, adr):
        if start and d < pd.Timestamp(start): continue
        if era == '2026' and pd.Timestamp('2026-03-10') <= d <= pd.Timestamp('2026-03-20'): continue
        if not (abs(m) > q) or np.isnan(r) or m == 0: continue
        if era == 'A' and len(np.unique(S[d][3])) < 50: continue
        out.append(dict(day=d, era=era, a=S[d], dir=np.sign(m), adr=r))
    return out


def sim(t, k):
    o, h, l, c = t['a']; d = t['dir']; ep = o[E0]
    O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
    R = 0.25 * t['adr'] / 1e4 * ep; e0 = O[E0]
    if k is None:
        return C[END] - e0, END, 'close', (H[E0:END + 1] - e0).max(), (L[E0:END + 1] - e0).min()
    stop = e0 - k * R; best = e0; mfe = 0.0; mae = 0.0
    for i in range(E0, END + 1):
        if L[i] <= stop:
            fill = min(O[i], stop)
            return fill - e0, i, 'stop', max(mfe, H[i] - e0), min(mae, fill - e0)
        mfe = max(mfe, H[i] - e0); mae = min(mae, L[i] - e0)
        best = max(best, C[i]); stop = max(stop, best - k * R)
    return C[END] - e0, END, 'close', mfe, mae


def summary(g, money):
    x = g.net_bp.values; w = x[x > 0]; ls = x[x <= 0]
    eq = np.cumsum(g.usd.values if money else x)
    m = s = 0
    for z in x:
        m = m + 1 if z <= 0 else 0; s = max(s, m)
    out = dict(trades=len(x), mean_bp=x.mean(), median_bp=float(np.median(x)), win=(x > 0).mean(), avg_win_bp=w.mean(), avg_loss_bp=ls.mean(),
               pf=w.sum() / -ls.sum(), sharpe=x.mean() / x.std(), worst_bp=x.min(), best_bp=x.max(), streak=s,
               avg_win_R=g.Rmult[g.net_bp > 0].mean(), avg_loss_R=g.Rmult[g.net_bp <= 0].mean(), exp_R=g.Rmult.mean(),
               stop_share=(g.why == 'stop').mean(), mins_median=float(g.mins.median()), maxdd=float((eq - np.maximum.accumulate(eq)).min()))
    if money:
        gi = g.set_index('day').usd
        mo = gi.resample('M').sum(); cnt = gi.resample('M').count(); mo = mo[cnt > 0]
        out.update(total_usd=g.usd.sum(), per_trade_usd=g.usd.mean(), months=len(mo), pos_months=(mo > 0).mean(), worst_month=mo.min(),
                   best_month=mo.max(), worst_usd=g.usd.min(), best_usd=g.usd.max(), trades_per_year=len(g) / max(1, g.day.dt.year.nunique()))
    return {k: (round(float(v), 4) if isinstance(v, (float, np.floating)) else int(v)) for k, v in out.items()}


def main():
    A, B = load()
    M = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))
    X26 = pd.concat([M['old'][M['old'].index >= '2025-01-01'], M['new']]); X26 = X26[~X26.index.duplicated()].sort_index()
    R26 = X26.between_time('09:30', '15:59'); R26 = R26[R26.index.dayofweek < 5]
    S26 = to_sessions(R26, ['open', 'high', 'low', 'close'])
    T = entries(A, 'A') + entries(B, 'B') + entries(S26, '2026', start='2026-01-01')
    rows = []
    for t in T:
        ep = t['a'][0][E0]; Rpt = 0.25 * t['adr'] / 1e4 * ep
        cost_pt = 0.942 / 1e4 * ep if t['era'] == 'A' else 1.5
        for name, k in (('ODM1', None), ('ODM1-T 1R', 1.0), ('ODM1-T 1.5R', 1.5)):
            g, ix, why, mfe, mae = sim(t, k); net_pt = g - cost_pt; rk = Rpt * (k or 1)
            rows.append(dict(day=t['day'], era=t['era'], v=name, side='LONG' if t['dir'] > 0 else 'SHORT', ep=ep, R_pt=rk,
                             net_bp=net_pt / ep * 1e4, net_pt=net_pt, usd=net_pt * 2.0, mins=ix - E0 + 1, why=why,
                             mfe_R=mfe / rk, mae_R=mae / rk, Rmult=net_pt / rk))
    D = pd.DataFrame(rows); D['year'] = D.day.dt.year
    print('trades:', D[D.v == 'ODM1'].groupby('era').size().to_dict())
    ab = D[(D.v == 'ODM1') & D.era.isin(['A', 'B'])].net_bp.mean(); v2b = D[(D.v == 'ODM1-T 1R') & (D.era == 'B')].net_bp.mean()
    print(f'boundary: ODM1 two-era {ab:+.2f} (expect +8.75) | ODM1-T 1R era B {v2b:+.2f} (expect +4.59)')
    site = {'variants': ['ODM1', 'ODM1-T 1R', 'ODM1-T 1.5R'], 'summary': {}, 'yearly': {}, 'monthly': {}, 'equity': {}, 'hist': {},
            'sides': {}, 'weekday': {}, 'exits': {}, 'mc': {}}
    for v in site['variants']:
        G = D[D.v == v]
        site['summary'][v] = {'A': summary(G[G.era == 'A'], False), 'B': summary(G[G.era == 'B'], True), '2026': summary(G[G.era == '2026'], True)}
        yr = G.groupby('year').agg(trades=('net_bp', 'size'), mean_bp=('net_bp', 'mean'), win=('net_bp', lambda s: (s > 0).mean()),
                                   usd=('usd', 'sum')).reset_index()
        yr['usd'] = yr.usd.where(yr.year >= 2020)
        site['yearly'][v] = [{k: (None if (isinstance(val, float) and np.isnan(val)) else (round(float(val), 3) if k != 'year' and k != 'trades' else int(val)))
                              for k, val in r.items()} for r in yr.to_dict('records')]
        gb = G[G.era.isin(['B', '2026'])].set_index('day').usd; mo = gb.resample('M').sum(); cnt = gb.resample('M').count(); mo = mo[cnt > 0]
        site['monthly'][v] = [{'m': d.strftime('%Y-%m'), 'usd': round(float(u), 1)} for d, u in mo.items()]
        ga, gbb = G[G.era == 'A'], G[G.era.isin(['B', '2026'])]
        site['equity'][v] = {'A_bp': [[str(d.date()), round(float(y), 1)] for d, y in zip(ga.day, np.cumsum(ga.net_bp.values))],
                             'B_usd': [[str(d.date()), round(float(y), 1)] for d, y in zip(gbb.day, np.cumsum(gbb.usd.values))]}
        h, edges = np.histogram(np.clip(G[G.era.isin(['A', 'B'])].Rmult, -3, 5.99), bins=np.arange(-3, 6.5, 0.5))
        site['hist'][v] = [{'lo': float(a), 'n': int(n)} for a, n in zip(edges[:-1], h)]
        GAB = G[G.era.isin(['A', 'B'])]
        site['sides'][v] = [{'side': s, 'n': int(len(g)), 'mean_bp': round(float(g.net_bp.mean()), 2)} for s, g in GAB.groupby('side')]
        site['weekday'][v] = [{'wd': w, 'n': int((GAB.day.dt.day_name() == w).sum()), 'mean_bp': round(float(GAB[GAB.day.dt.day_name() == w].net_bp.mean()), 2)}
                              for w in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']]
        site['exits'][v] = {'stop_share': round(float((GAB.why == 'stop').mean()), 3), 'mins_median': float(GAB.mins.median()),
                            'mins_p25': float(GAB.mins.quantile(.25)), 'mins_p75': float(GAB.mins.quantile(.75)),
                            'mfe_R_median': round(float(GAB.mfe_R.median()), 2), 'mae_R_median': round(float(GAB.mae_R.median()), 2)}
        u = G[G.era == 'B'].usd.values; rng = np.random.default_rng(132); yrs, dds = [], []
        for _ in range(10000):
            s = rng.choice(u, 74); eq = np.cumsum(s); yrs.append(s.sum()); dds.append((eq - np.maximum.accumulate(eq)).min())
        yrs, dds = np.array(yrs), np.array(dds); gB = G[G.era == 'B']
        site['mc'][v] = dict(median=float(np.median(yrs)), p5=float(np.percentile(yrs, 5)), p95=float(np.percentile(yrs, 95)),
                             p_loss=float((yrs < 0).mean()), dd_p50=float(np.median(dds)), dd_p99=float(np.percentile(dds, 1)),
                             capital_dd20=float(-np.percentile(dds, 1) / 0.20),
                             risk_usd_median=float((gB.R_pt * 2.0).median()) if v != 'ODM1' else None,
                             risk_cfd10_median=float((gB.R_pt * 0.10).median()) if v != 'ODM1' else None,
                             cfd10_per_trade=float((gB.net_pt * 0.10).mean()))
    site['meta'] = dict(built='2026-10-18', n_A=int((D.era == 'A').sum() / 3), n_B=int((D.era == 'B').sum() / 3), n_26=int((D.era == '2026').sum() / 3))
    json.dump(site, open('reports/odm1t_site_data.json', 'w'))
    for v in site['variants']:
        s = site['summary'][v]
        print(v, '| A', {k: s['A'][k] for k in ('trades', 'mean_bp', 'win', 'sharpe', 'worst_bp')},
              '| B', {k: s['B'][k] for k in ('mean_bp', 'win', 'sharpe', 'per_trade_usd', 'total_usd', 'maxdd', 'pos_months', 'worst_usd')},
              '| 2026', {k: s['2026'][k] for k in ('trades', 'mean_bp', 'total_usd')},
              '| MC', {k: round(site['mc'][v][k], 2) for k in ('median', 'p_loss', 'capital_dd20')}, site['exits'][v])


if __name__ == '__main__':
    main()
