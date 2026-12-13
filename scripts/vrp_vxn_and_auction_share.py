"""v23.127 per reports/PREREG_VRP_VXN_AND_AUCTION_SHARE_V23_127.md."""
import sys
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
A, B = load()
SUBS = ([2011, 2015, 2019, 2022, 2025], ['12-15', '16-19', '20-22', '23-25'])
# ---------- (a) VRP with VXN (same construction as v23.126) ----------
V = pd.read_csv('data/cboe/VXN_History.csv', parse_dates=['DATE']).set_index('DATE').CLOSE; vidx = V.index
parts = []
for era, S in (('A', A), ('B', B)):
    days = [d for d in sorted(S) if not (era == 'A' and len(np.unique(S[d][3])) < 50)]
    di = pd.DatetimeIndex(days); cl = pd.Series([S[d][3][389] for d in days], index=di); op = pd.Series([S[d][0][0] for d in days], index=di)
    r = np.log(cl / cl.shift(1))
    if era == 'B': r[di.year != pd.Series(di).shift(1).dt.year.values] = np.nan
    rv = (r.rolling(20, min_periods=18).std() * np.sqrt(252) * 100).shift(1)
    vx = [V.iloc[vidx.searchsorted(d) - 1] if vidx.searchsorted(d) > 0 else np.nan for d in di]
    D = pd.DataFrame({'day': di, 'vrp': np.array(vx) - rv.values, 'ret': ((cl / op - 1) * 1e4).values, 'op': op.values})
    D['cost'] = 0.942 if era == 'A' else 1.5 / D.op * 1e4
    D = D.dropna(subset=['vrp']).reset_index(drop=True); D['top'] = D.vrp > D.vrp.shift(1).rolling(250, min_periods=120).quantile(2 / 3); parts.append(D)
D = pd.concat(parts); D['sub'] = pd.cut(D.day.dt.year, *SUBS); D['net'] = D.ret - D.cost
rho, p = stats.spearmanr(D.vrp, D.ret); P = {'v126_T1': 0.7969 / 2, 'v126_T2': 0.7969 / 2}   # v23.126 raw one-sided p's are not stored; use Holm-adjusted/2 as a conservative stand-in
P['T1'] = p / 2 if rho > 0 else 1 - p / 2
sr = D.groupby('sub', observed=True).apply(lambda g: stats.spearmanr(g.vrp, g.ret)[0]).round(3)
X = D[D.top]; ex = (X.groupby('sub', observed=True).net.mean() - D.groupby('sub', observed=True).net.mean()).round(2)
t_ = stats.ttest_ind(X.net, D[~D.top].net, equal_var=False); P['T2'] = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
print(f"(a) VRP-VXN: sessions {len(D)}, median VRP {D.vrp.median():.2f} | T1 rho {rho:+.4f} by sub {sr.to_dict()} | T2 top long {X.net.mean():+.2f} vs all {D.net.mean():+.2f}, excess by sub {ex.to_dict()}")
h = dict(zip(P, multipletests(list(P.values()), method='holm')[1].round(4)))
print(f"    Holm (4 tests): T1 {h['T1']} PASS {bool((sr > 0).all() and h['T1'] < .05)} | T2 {h['T2']} PASS {bool((ex > 0).all() and h['T2'] < .05)}")
# ---------- (b) auction share on ODM1 days ----------
rows = []
for era, S in (('A', A), ('B', B)):
    days = sorted(S); ms = [(S[d][3][4] / S[d][0][0] - 1) * 1e4 for d in days]
    cut = pd.Series(np.abs(ms)).shift(1).rolling(250, min_periods=120).quantile(2 / 3).values
    E = []
    for d, m, q in zip(days, ms, cut):
        o, h_, l, c = S[d]
        if era == 'A' and len(np.unique(c)) < 50: continue
        if not (abs(m) > q) or m == 0: continue
        cost = 0.942 if era == 'A' else 1.5 / o[5] * 1e4
        E.append(dict(day=pd.Timestamp(d), era=era, share=((c[0] / o[0] - 1) * 1e4) / m, net=np.sign(m) * (c[389] / o[5] - 1) * 1e4 - cost))
    E = pd.DataFrame(E); E['med'] = E.share.shift(1).rolling(120, min_periods=60).median(); rows.append(E.dropna(subset=['med']))
E = pd.concat(rows); E['grp'] = np.where(E.share >= E.med, 'AUCTION', 'BUILD'); E['sub'] = pd.cut(E.day.dt.year, *SUBS)
a, b = E[E.grp == 'AUCTION'], E[E.grp == 'BUILD']
t_ = stats.ttest_ind(a.net, b.net, equal_var=False)
diff = (a.groupby('sub', observed=True).net.mean() - b.groupby('sub', observed=True).net.mean()).round(2)
print(f"(b) ODM1 days {len(E)} | share median {E.share.median():.2f} | AUCTION n {len(a)} {a.net.mean():+.2f} bp vs BUILD n {len(b)} {b.net.mean():+.2f} bp | diff by sub {diff.to_dict()} | two-sided p {t_.pvalue:.4f}")
print('    PASS', bool(((diff > 0).all() or (diff < 0).all()) and t_.pvalue < .05))
