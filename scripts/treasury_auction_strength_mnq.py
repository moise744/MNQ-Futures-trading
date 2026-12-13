"""Treasury auction demand strength -> MNQ afternoon, per reports/PREREG_TREASURY_AUCTION_STRENGTH_V23_22.md.
Discovery on MNQ 2020-2025 (S2 2026 never computed). Auction results first-known 13:00 ET; decision at the 13:01 bar close."""
import pickle, re
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
NY = 'America/New_York'
A = pd.read_csv('data/treasury_auctions/coupon_auctions_2011_2025.csv', parse_dates=['auctionDate'])
def tenor(s):
    y = int(re.search(r'(\d+)-Year', s).group(1)); m = re.search(r'(\d+)-Month', s)
    return round(y + (int(m.group(1)) / 12 if m else 0))
A['tenor'] = A.securityTerm.map(tenor)
A = A[A.tenor.isin([5, 7, 10, 20, 30]) & (A.closingTimeCompetitive == '01:00 PM')].dropna(subset=['bidToCoverRatio']).sort_values('auctionDate')
A['ind'] = A.indirectBidderAccepted / A.competitiveAccepted
def causal_z(x):
    m = x.shift(1).rolling(8, min_periods=6).mean(); s = x.shift(1).rolling(8, min_periods=6).std()
    return (x - m) / s
A['s'] = A.groupby('tenor').bidToCoverRatio.transform(causal_z)
A['s2'] = A.groupby('tenor').ind.transform(causal_z)
day = A.dropna(subset=['s', 's2']).groupby(A.auctionDate.dt.date)[['s', 's2']].mean()
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
def win(g, d):
    w = g[(g.index >= pd.Timestamp(f'{d} 13:02', tz=NY))]
    return w.high.max() - w.low.min()
keys = sorted(k for k in D if pd.Timestamp('2019-11-01').date() <= k < pd.Timestamp('2026-01-01').date())
wr = pd.Series({pd.Timestamp(k): win(D[k], k) for k in keys})
R = []
for d, r in day.iterrows():
    if not (pd.Timestamp('2020-01-01').date() <= d < pd.Timestamp('2026-01-01').date()) or d not in D: continue
    g = D[d]; c = g.close
    c1300, c1301, c1559 = (c.get(pd.Timestamp(f'{d} {t}', tz=NY)) for t in ('13:00', '13:01', '15:59'))
    c1259 = c.get(pd.Timestamp(f'{d} 12:59', tz=NY))
    if None in (c1301, c1559, c1259): continue
    base = wr[wr.index < pd.Timestamp(d)].iloc[-20:].mean()
    R.append(dict(day=pd.Timestamp(d), s=r.s, s2=r.s2, ret=c1559 - c1301, rng=win(g, d) / base, react=c1301 - c1259))
X = pd.DataFrame(R); X['half'] = np.where(X.day.dt.year <= 2022, '2020-22', '2023-25')
print(f'auction days 2020-2025: {len(X)} (auctions in window {len(A[(A.auctionDate >= "2020-01-01") & (A.auctionDate < "2026-01-01")])})')
res = []
for lab, a, b in [('A1 s -> ret', X.s, 'ret'), ('A2 |s| -> rng', X.s.abs(), 'rng'), ('A3 s2 -> ret', X.s2, 'ret'), ('A4 |s2| -> rng', X.s2.abs(), 'rng')]:
    r = stats.spearmanr(a, X[b]); res.append(r.pvalue)
    print(f'{lab}: rho {r.correlation:+.3f} p {r.pvalue:.3f} | halves', {h: round(stats.spearmanr(a[g.index], g[b]).correlation, 3) for h, g in X.groupby('half')},
          '| years', {y: round(stats.spearmanr(a[g.index], g[b]).correlation, 2) for y, g in X.groupby(X.day.dt.year)})
print('Holm:', np.round(multipletests(res, method='holm')[1], 3))
print(f'descriptive: s vs 12:59->13:01 reaction rho {stats.spearmanr(X.s, X.react).correlation:+.3f} (p {stats.spearmanr(X.s, X.react).pvalue:.3f})')
for col in ('s', 's2'):
    net = np.sign(X[col]) * X.ret - 1.5
    print(f'trade sign({col}) 13:01->15:59 net: mean {net.mean():+.2f} p {stats.ttest_1samp(net, 0).pvalue:.3f} | halves', {h: round(net[g.index].mean(), 2) for h, g in X.groupby('half')})
X['q'] = pd.qcut(X.s, 3, labels=['weak', 'mid', 'strong'])
print(X.groupby(['q', 'half'], observed=True).ret.agg(['mean', 'count']).round(1).unstack())
X.to_csv('reports/treasury_auction_strength_sessions.csv', index=False)
