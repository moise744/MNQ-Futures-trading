"""v23.78 intraday periodicity two-era, per reports/PREREG_INTRADAY_PERIODICITY_TWO_ERA_V23_78.md"""
import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
NY = 'America/New_York'
EDGES = [f'{h:02d}:{m:02d}' for h, m in [(9, 59), (10, 29), (10, 59), (11, 29), (11, 59), (12, 29), (12, 59), (13, 29), (13, 59), (14, 29), (14, 59), (15, 29), (15, 59)]]
def slots(R, o, c, cost_bp):
    rows = []
    for d, g in R.groupby(R.index.date):
        if len(g) < 380: continue
        px = [g[o].iloc[0]]
        for e in EDGES:
            v = g[c].get(pd.Timestamp(f'{d} {e}', tz=NY))
            if v is None: break
            px.append(v)
        if len(px) < 14: continue
        r = np.diff(px) / np.array(px[:-1]) * 1e4
        rows.append([pd.Timestamp(d), cost_bp if cost_bp else 1.5 / px[0] * 1e4, *r])
    S = pd.DataFrame(rows, columns=['day', 'cost'] + [f's{j}' for j in range(13)]).sort_values('day').reset_index(drop=True)
    out = []
    for j in range(13):
        col = S[f's{j}']; sig = col.shift(1).rolling(20, min_periods=15).mean()
        out.append(pd.DataFrame(dict(day=S.day, slot=j, sig=sig, ret=col, cost=S.cost)))
    return pd.concat(out).dropna()
X = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
X = X[~X.index.duplicated()]; R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]
A = slots(R, 'o', 'c', 0.942)
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
B = slots(pd.concat([g for k, g in D.items() if 2020 <= k.year <= 2025]).sort_index(), 'open', 'close', None)
P = pd.concat([A, B]).reset_index(drop=True)
P['sub'] = pd.cut(P.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
P['gross'] = np.sign(P.sig) * P.ret; P['net'] = P.gross - P.cost
# boundary check: slot returns compound to the session open->15:59 return
chk = B.groupby('day').ret.apply(lambda r: (np.prod(1 + r / 1e4) - 1) * 1e4).iloc[:3]; print('boundary (compounded slot returns, bp):', chk.round(1).tolist())
res = {}
for name, sub in (('P1 all slots', P), ('P2 first+last', P[P.slot.isin([0, 12])])):
    rho, p = stats.spearmanr(sub.sig, sub.ret); bys = {k: round(stats.spearmanr(g.sig, g.ret)[0], 3) for k, g in sub.groupby('sub', observed=True)}
    res[name] = p if rho > 0 else 1.0; print(f'{name}: n {len(sub)} rho {rho:+.4f} p {p:.4f} | by sub {bys}')
t = stats.ttest_1samp(P.net, 0); res['P3 trade'] = t.pvalue / 2 if t.statistic > 0 else 1.0
print(f"P3 trade: net {P.net.mean():+.3f} bp gross {P.gross.mean():+.3f} p {t.pvalue:.4f} | net by sub {P.groupby('sub', observed=True).net.mean().round(3).to_dict()} | gross by sub {P.groupby('sub', observed=True).gross.mean().round(3).to_dict()}")
print('per slot gross (bp):', P.groupby('slot').gross.mean().round(2).to_dict())
print('Holm:', dict(zip(res, multipletests(list(res.values()), method='holm')[1].round(3))))
