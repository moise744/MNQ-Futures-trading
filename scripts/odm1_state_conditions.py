"""v23.123 per reports/PREREG_ODM1_STATE_CONDITIONS_V23_123.md."""
import sys
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
A, B = load()
O = pd.read_csv('reports/odm1_trades.csv', parse_dates=['day'])
info = {}
for era, S in (('A', A), ('B', B)):
    days = sorted(S); cl = pd.Series([S[d][3][389] for d in days], index=pd.DatetimeIndex(days))
    r20 = np.log(cl / cl.shift(20)).shift(1)                                  # prior 20 sessions, closes up to d-1
    if era == 'B': r20[cl.index.year != pd.Series(cl.index).shift(21).dt.year.values] = np.nan
    for d in days:
        info[(era, pd.Timestamp(d))] = dict(r20=r20.get(pd.Timestamp(d)), nuniq=len(np.unique(S[d][3])))
O['r20'] = [info.get((e, d), {}).get('r20') for e, d in zip(O.era, O.day)]
O['nuniq'] = [info.get((e, d), {}).get('nuniq', 0) for e, d in zip(O.era, O.day)]
n0 = len(O); O = O[O.nuniq >= 50].copy(); print(f'ODM1 trades {n0}, dropped frozen-quote sessions {n0 - len(O)}')
V = pd.read_csv('data/cboe/VIX_History.csv', parse_dates=['DATE']).set_index('DATE').CLOSE
vq_hi = V.shift(1).rolling(250, min_periods=200).quantile(2 / 3); vq_lo = V.shift(1).rolling(250, min_periods=200).quantile(1 / 3)
# prior-day VIX close (PIT: known after the prior session) and its causal terciles from the 250 days before that
vprev = V.reindex(O.day, method='ffill').values  # placeholder replaced below
pv = V.shift(0); idx = V.index
def prior(d):
    i = idx.searchsorted(d) - 1; return (V.iloc[i], vq_hi.iloc[i], vq_lo.iloc[i]) if i >= 0 else (np.nan,) * 3
P = np.array([prior(d) for d in O.day])
O['S1'] = np.where(P[:, 0] > P[:, 1], 'HIGH', np.where(P[:, 0] < P[:, 2], 'LOW', 'MID'))
O['S2'] = np.where(O.r20.isna(), None, np.where(np.sign(O.r20) == O.dir, 'WITH', 'AGAINST'))
O['S3'] = np.where(O.gap == 0, None, np.where(np.sign(O.gap) == O.dir, 'GAP-WITH', 'GAP-AGAINST'))
TESTS = {'S1': ('HIGH', 'LOW', 1), 'S2': ('WITH', 'AGAINST', 1), 'S3': ('GAP-WITH', 'GAP-AGAINST', 2)}
P_, ok = {}, {}
for s, (g1, g2, sides) in TESTS.items():
    a, b = O[O[s] == g1], O[O[s] == g2]
    t_ = stats.ttest_ind(a.net, b.net, equal_var=False)
    P_[s] = (t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2) if sides == 1 else t_.pvalue
    sa, sb = a.groupby('sub').net.mean(), b.groupby('sub').net.mean(); diff = (sa - sb).round(2)
    fav = a if (sides == 1 or a.net.mean() >= b.net.mean()) else b
    favsub = fav.groupby('sub').net.mean().round(2)
    sign_ok = (diff > 0).all() if sides == 1 else ((diff > 0).all() or (diff < 0).all())
    ok[s] = bool(sign_ok and (favsub > 0).all())
    print(f"{s}: {g1} n {len(a)} mean {a.net.mean():+.2f} bp | {g2} n {len(b)} mean {b.net.mean():+.2f} bp | diff by sub {diff.to_dict()} | favoured-group net by sub {favsub.to_dict()}")
for s, h in zip(P_, multipletests(list(P_.values()), method='holm')[1]): print(f"  {s}: Holm {h:.4f} PASS {ok[s] and h < .05}")
print('S1 MID (descriptive):', round(O[O.S1 == 'MID'].net.mean(), 2), 'n', int((O.S1 == 'MID').sum()))
