"""OPT-1: real-chain shortlist of <= $10 max-loss defined-risk option trades (snapshot = Cboe delayed quotes at the 2026-11-04 close).
For each contract/spread: max loss incl. fees, max profit, breakeven, required move, P(profit) two ways, expected value two ways.
  risk-neutral: lognormal with the option's own IV (what the market's prices imply);
  empirical:   2006-2026 index paths, h-day log returns normalised by the vol index at the start (VXN for Nasdaq, VIX for S&P),
               rescaled to today's vol index; drift kept as in history. EV = mean payoff - cost (incl. exit fees if it pays).
Underlying = parity-implied forward per expiry (the snapshot's 'current_price' is a stale after-hours print)."""
import os, sys
MODE = os.environ.get('OPT_MODE', 'A')   # A = vol-normalised; B = raw returns from days with the vol index within +-15% of today
sys.path.insert(0, 'scripts/options')
import numpy as np, pandas as pd
from opt_common import chain, fee, MULT, daily_index, z_paths

SNAP = 'data/options_snapshots/2026-11-05'
IDX = {'QQQ': ('data/options_snapshots/fred_NASDAQ100.csv', 'data/options_snapshots/VXN_live.csv'),
       'XSP': ('data/options_snapshots/fred_SP500.csv', 'data/options_snapshots/VIX_live.csv')}
IDX['SPY'] = IDX['NANOS'] = IDX['XSP']
VOLNOW = {}
for u, (_, vf) in IDX.items():
    v = pd.read_csv(vf); VOLNOW[u] = float(v.CLOSE.iloc[-1]); assert v.DATE.iloc[-1] == '11/04/2026'
T0 = pd.Timestamp('2026-11-04'); CAP = 10.0
bdays = lambda e: int(np.busday_count(T0.date(), pd.Timestamp(e).date()))
Z = {}
rows = []
for u, f in (('QQQ', 'QQQ'), ('XSP', '_XSP'), ('SPY', 'SPY'), ('NANOS', '_NANOS')):
    c, _, ts = chain(f'{SNAP}/{f}.json', u); m = MULT[u]
    if u not in Z: Z[u] = daily_index(*IDX[u])
    xsp = None
    if u == 'NANOS': xsp = chain(f'{SNAP}/_XSP.json', 'XSP')[0]
    for ex in sorted(c.exp.unique()):
        h = bdays(ex)
        if h < 1 or h > 10: continue
        g = c[c.exp == ex].copy()
        if u == 'NANOS':     # no live NANOS quotes after hours: use the XSP quotes of the same strike/expiry (same index, same strikes)
            g = g.merge(xsp[xsp.exp == ex][['cp', 'K', 'bid', 'ask', 'iv']], on=['cp', 'K'], suffixes=('_n', ''), how='inner')
        piv = g.pivot_table(index='K', columns='cp', values=['bid', 'ask'])
        mid = ((piv['bid'] + piv['ask']) / 2).dropna(); mid = mid[(piv['bid'] > 0).all(1)]
        k_atm = (mid.C - mid.P).abs().idxmin(); F = k_atm + mid.C[k_atm] - mid.P[k_atm]
        z = z_paths(Z[u], h).values; sig = VOLNOW[u] / 100 * np.sqrt(h / 252); ST = F * np.exp(z * sig)
        if MODE == 'B':
            dfi = Z[u]; rr = np.log(dfi.px.shift(-h) / dfi.px); sel = dfi.iv.between(VOLNOW[u] * 0.85, VOLNOW[u] * 1.15)
            ST = F * np.exp(rr[sel].dropna().values)
        atm_iv = g[(g.K == k_atm)].iv.mean()

        def ev_of(payoff_fn, cost, legs_exit):
            pay = payoff_fn(ST) * m
            exitfee = np.where(pay > 0, legs_exit, 0.0)
            pnl = pay - exitfee - cost
            return pnl.mean(), (pnl > 0).mean(), np.quantile(pnl, [.1, .5, .9])

        def rn(payoff_fn, cost, legs_exit):           # risk-neutral: lognormal with the ATM IV of this expiry
            zz = np.random.default_rng(0).standard_normal(20000); s = atm_iv * np.sqrt(h / 252)
            pay = payoff_fn(F * np.exp(-s * s / 2 + s * zz)) * m; pnl = pay - np.where(pay > 0, legs_exit, 0) - cost
            return (pnl > 0).mean()
        q = g[(g.ask > 0) & (g.bid >= 0)]
        for r in q.itertuples():                    # single long options
            cost = r.ask * m + fee(u, r.ask)
            if cost > CAP: continue
            ex_fee = 0.0 if u in ('XSP', 'NANOS') else fee(u, r.bid)    # cash-settled index: no closing trade needed
            pf = (lambda S, K=r.K: np.maximum(S - K, 0)) if r.cp == 'C' else (lambda S, K=r.K: np.maximum(K - S, 0))
            ev, pp, qs = ev_of(pf, cost, ex_fee); be = r.K + r.ask if r.cp == 'C' else r.K - r.ask
            rows.append(dict(under=u, exp=pd.Timestamp(ex).date(), h=h, type='long ' + ('call' if r.cp == 'C' else 'put'), legs=f'{r.cp}{r.K:g}',
                             F=round(F, 2), cost=round(cost, 2), max_profit='unlimited' if r.cp == 'C' else round((r.K - r.ask) * m - ex_fee, 0),
                             breakeven=round(be, 2), move_needed_pct=round((be / F - 1) * 100, 2), move_sd=round(np.log(be / F) / sig, 2),
                             P_rn=rn(pf, cost, ex_fee), P_emp=pp, EV=ev, EV_pct=ev / cost, p10=qs[0], p50=qs[1], p90=qs[2],
                             spread_pct=(r.ask - r.bid) / r.ask if r.ask else np.nan, oi=getattr(r, 'oi', np.nan), vol=getattr(r, 'vol', np.nan)))
        for cp in ('C', 'P'):                        # vertical debit spreads, width 1-10 strikes
            s = q[q.cp == cp].sort_values('K').reset_index(drop=True)
            for i in range(len(s)):
                for j in range(1, 11):
                    a, b = (i, i + j) if cp == 'C' else (i, i - j)
                    if b < 0 or b >= len(s): continue
                    L, Sh = s.iloc[a], s.iloc[b]
                    if Sh.bid <= 0: continue
                    debit = L.ask - Sh.bid; w = abs(Sh.K - L.K)
                    if debit <= 0 or debit >= w: continue
                    cost = debit * m + fee(u, L.ask) + fee(u, Sh.bid)
                    if cost > CAP: continue
                    ex_fee = 0.0 if u in ('XSP', 'NANOS') else fee(u, 0.1) * 2
                    if cp == 'C': pf = lambda S, k1=L.K, k2=Sh.K: np.clip(S - k1, 0, k2 - k1)
                    else: pf = lambda S, k1=L.K, k2=Sh.K: np.clip(k1 - S, 0, k1 - k2)
                    ev, pp, qs = ev_of(pf, cost, ex_fee); be = L.K + debit if cp == 'C' else L.K - debit
                    mp = w * m - cost - ex_fee
                    rows.append(dict(under=u, exp=pd.Timestamp(ex).date(), h=h, type=('call' if cp == 'C' else 'put') + ' debit spread',
                                     legs=f'+{cp}{L.K:g} / -{cp}{Sh.K:g}', F=round(F, 2), cost=round(cost, 2), max_profit=round(mp, 2),
                                     breakeven=round(be, 2), move_needed_pct=round((be / F - 1) * 100, 2), move_sd=round(np.log(be / F) / sig, 2),
                                     P_rn=rn(pf, cost, ex_fee), P_emp=pp, EV=ev, EV_pct=ev / cost, p10=qs[0], p50=qs[1], p90=qs[2],
                                     spread_pct=((L.ask - L.bid) + (Sh.ask - Sh.bid)) / max(debit, 1e-9) / 2,
                                     oi=min(getattr(L, 'oi', 0), getattr(Sh, 'oi', 0)), vol=min(getattr(L, 'vol', 0), getattr(Sh, 'vol', 0))))
R = pd.DataFrame(rows)
R['RR'] = pd.to_numeric(R.max_profit, errors='coerce') / R.cost
R.to_csv(f'reports/options/opt1_candidates_{MODE}.csv', index=False)
pd.set_option('display.width', 300); pd.set_option('display.max_columns', 30)
print('vol index today', VOLNOW, ' candidates', len(R), R.groupby(['under', 'type']).size().to_dict())
print('\nshare of candidates with empirical EV > 0:', round((R.EV > 0).mean(), 3), ' by type:', R.groupby('type').EV.apply(lambda x: round((x > 0).mean(), 3)).to_dict())
print('mean EV % of risk by type:', R.groupby(['under', 'type']).EV_pct.mean().round(3).to_dict())
liq = R[(R.oi >= 50) | (R.vol >= 50)]
cols = ['under', 'exp', 'type', 'legs', 'F', 'cost', 'max_profit', 'RR', 'breakeven', 'move_needed_pct', 'move_sd', 'P_rn', 'P_emp', 'EV', 'EV_pct', 'p90', 'oi', 'vol']
print('\nTOP 25 by empirical EV (liquid: OI or volume >= 50):\n' + liq.sort_values('EV', ascending=False).head(25)[cols].round(3).to_string(index=False))
print('\nRR >= 3 and liquid, best EV:\n' + liq[liq.RR >= 3].sort_values('EV', ascending=False).head(15)[cols].round(3).to_string(index=False))
