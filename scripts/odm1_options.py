"""v23.172 per reports/PREREG_ODM1_OPTIONS_V23_172.md: ODM1 signal with a bought (modelled) option."""
import sys
import numpy as np, pandas as pd
from scipy import stats
from scipy.stats import norm
from statsmodels.stats.multitest import multipletests
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, E0, END
Y = 252 * 390.0


def bs(S, K, T, v, call):
    if T <= 0: return max(S - K, 0.0) if call else max(K - S, 0.0)
    d1 = (np.log(S / K) + 0.5 * v * v * T) / (v * np.sqrt(T)); d2 = d1 - v * np.sqrt(T)
    return S * norm.cdf(d1) - K * norm.cdf(d2) if call else K * norm.cdf(-d2) - S * norm.cdf(-d1)


V = pd.read_csv('data/cboe/VXN_History.csv'); V['DATE'] = pd.to_datetime(V.DATE); V = V.set_index('DATE').CLOSE.sort_index()
STRUCT = [(exp, m) for exp in ('0DTE', '1DTE') for m in (0.0, 0.0025, 0.005)]
A, B = load(); rows = []
for era, S in (('A', A), ('B', B)):
    for t in entries(S, era)[0]:
        prior = V[V.index < t['day']]
        if not len(prior): continue
        vx = prior.iloc[-1] / 100.0; o, h, l, c = t['a']; S0, S1 = o[E0], c[END]
        for exp, m in STRUCT:
            T0 = (385 + (390 if exp == '1DTE' else 0)) / Y; T1 = (1 + (390 if exp == '1DTE' else 0)) / Y
            for d in (1, -1):                                    # both directions, for the placebo
                K = S0 * (1 + d * m)
                for mult in (1.0, 1.2, 1.5):
                    p0, p1 = bs(S0, K, T0, vx * mult, d > 0), bs(S1, K, T1, vx * mult, d > 0)
                    for hs in (0.02, 0.05):
                        if mult != 1.0 and hs != 0.02: continue
                        ret = (p1 * (1 - hs) - p0 * (1 + hs)) / (p0 * (1 + hs))
                        rows.append(dict(era=era, day=t['day'], exp=exp, m=m, sig=int(t['dir']), d=d, mult=mult, hs=hs, ret=ret, qqq_contract=p0 * (1 + hs) / 41 * 100))
Z = pd.DataFrame(rows); Z['sub'] = pd.cut(Z.day.dt.year, bins=[2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
print('boundary: ODM1 days per era', Z.drop_duplicates('day').groupby('era').size().to_dict(), '(exp about 662 / 444)')


def streak(x):
    mx = c_ = 0
    for v in x: c_ = c_ + 1 if v < 0 else 0; mx = max(mx, c_)
    return mx


rng = np.random.default_rng(172); ps, res = [], []
for exp, m in STRUCT:
    G = Z[(Z.exp == exp) & (Z.m == m)]
    base = G[(G.mult == 1.0) & (G.hs == 0.02)]
    trade = base[base.d == base.sig].sort_values('day')
    piv = base.pivot_table(index='day', columns='d', values='ret')                       # placebo: random direction each day
    sims = [np.where(rng.choice([-1, 1], len(piv)) > 0, piv[1], piv[-1]).mean() for _ in range(1000)]
    stress12 = G[(G.mult == 1.2) & (G.d == G.sig)].ret.mean(); stress15 = G[(G.mult == 1.5) & (G.d == G.sig)].ret.mean()
    cost5 = G[(G.hs == 0.05) & (G.d == G.sig)].ret.mean()
    sub = trade.groupby('sub', observed=True).ret.mean(); eras = trade.groupby('era').ret.mean()
    tt = stats.ttest_1samp(trade.ret, 0); p1 = tt.pvalue / 2 if tt.statistic > 0 else 1 - tt.pvalue / 2
    ok = (sub > 0).all() and (eras > 0).all() and trade.ret.mean() > np.percentile(sims, 95) and stress12 > 0
    ps.append(p1); res.append((exp, m, ok))
    w = trade.ret[trade.ret > 0]; lo = trade.ret[trade.ret <= 0]
    usd = 10 * trade.set_index('day').ret; eq = usd.cumsum()
    print(f"\n=== {exp} strike {m * 100:.2f}% OTM ===  trades {len(trade)}")
    print(f"  mean return on premium {trade.ret.mean():+.1%} (median {trade.ret.median():+.1%}) | by era {eras.map('{:+.1%}'.format).to_dict()} | by sub-period {sub.map('{:+.1%}'.format).to_dict()}")
    print(f"  random-direction placebo 95th pct {np.percentile(sims, 95):+.1%} | IV x1.2 {stress12:+.1%} | IV x1.5 {stress15:+.1%} | 5% spread {cost5:+.1%}")
    print(f"  win {len(w) / len(trade):.0%} | avg win {w.mean():+.0%} vs avg loss {lo.mean():+.0%} | lose >90% of premium {(trade.ret < -0.9).mean():.0%} | doubles (>= +100%) {(trade.ret >= 1).mean():.0%} | longest losing run {streak(trade.ret.values)}")
    print(f"  one QQQ contract (QQQ ~ NDX/41, 100 shares) costs about ${trade.qqq_contract.median():,.0f} (median; era B ${trade[trade.era == 'B'].qqq_contract.median():,.0f})")
    print(f"  $10 per trade (base model): total ${usd.sum():+.0f} over {len(trade)} trades | per year {usd.groupby(usd.index.year).sum().round(0).astype(int).to_dict()} | worst drawdown ${(eq - eq.cummax()).min():.0f}")
hp = multipletests(ps, method='holm')[1]
for (exp, m, ok), p, h in zip(res, ps, hp): print(f"{exp} {m * 100:.2f}% OTM: one-sided p {p:.4f}, Holm {h:.3f} -> PASS {bool(ok)}")
Z.to_csv('reports/odm1_options_v23_172.csv', index=False)
