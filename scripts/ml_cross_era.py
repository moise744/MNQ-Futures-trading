"""v23.98 per reports/PREREG_ML_CROSS_ERA_V23_98.md: train on CFD 2013-2019, test once on MNQ 2020-2025."""
import sys
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score
sys.path.insert(0, 'scripts')
from two_era_rule_library import load

A, B = load()
def daily(path):
    x = pd.read_csv(path); x['DATE'] = pd.to_datetime(x.DATE); return x.set_index('DATE').CLOSE.astype(float)
VIX, V3M, COR = daily('data/cboe/VIX_History.csv'), daily('data/cboe/VIX3M_History.csv'), daily('data/cboe_corr/COR3M.csv')
z250 = lambda s: (s - s.shift(1).rolling(250, min_periods=200).mean()) / s.shift(1).rolling(250, min_periods=200).std()
VIXz, CORz, VR = z250(VIX), z250(COR), (VIX / V3M)
def prior(series, d):                                        # value of the latest date strictly before d (closes are known after the close)
    s = series[series.index < d]; return s.iloc[-1] if len(s) else np.nan


def frame(S, era):
    days = sorted(S); rows = []
    for k, d in enumerate(days):
        o, h, l, c = S[d]
        rows.append(dict(day=d, op=o[0], o1=o[1], o12=o[150], hi=h.max(), lo=l.min(), cl=c[389], c1529=c[359], c1159=c[149],
                         mhi=h[:150].max(), mlo=l[:150].min()))
    F = pd.DataFrame(rows)
    rth = F.cl / F.op - 1; rng = F.hi - F.lo
    F['f1'] = rth.shift(1); F['f2'] = (rng / rng.rolling(20).mean()).shift(1)
    F['f3'] = ((F.cl - F.lo) / rng.replace(0, np.nan)).shift(1)
    F['f4'] = F.cl.shift(1) / F.cl.shift(6) - 1; F['f5'] = F.cl.shift(1) / F.cl.shift(21) - 1
    F['f6'] = F.op / F.cl.shift(1) - 1; F['f7'] = (F.cl / F.c1529 - 1).shift(1)
    F['f8'] = F.day.dt.dayofweek.astype(float)
    F['f9'] = [prior(VIXz, d) for d in F.day]; F['f10'] = [prior(VR, d) for d in F.day]; F['f11'] = [prior(CORz, d) for d in F.day]
    F['f12'] = rth.rolling(20).std().shift(1)
    mr = F.mhi - F.mlo
    F['f13'] = F.c1159 / F.op - 1; F['f14'] = mr / mr.rolling(20).mean().shift(1)
    F['y1'] = (F.cl > F.o1).astype(int); F['r1'] = (F.cl / F.o1 - 1) * 1e4; F['ep1'] = F.o1
    F['y2'] = (F.cl > F.o12).astype(int); F['r2'] = (F.cl / F.o12 - 1) * 1e4; F['ep2'] = F.o12
    F['cost1'] = 0.942 if era == 'A' else 1.5 / F.o1 * 1e4; F['cost2'] = 0.942 if era == 'A' else 1.5 / F.o12 * 1e4
    F['era'] = era
    return F


F = pd.concat([frame(A, 'A'), frame(B, 'B')], ignore_index=True)
FE1 = [f'f{i}' for i in range(1, 13)]; FE2 = FE1 + ['f13', 'f14']
F = F.dropna(subset=FE2).reset_index(drop=True)
F = F[F.day >= '2013-01-01'].reset_index(drop=True)
F['sub'] = pd.cut(F.day.dt.year, [2012, 2016, 2019, 2022, 2025], labels=['13-16', '17-19', '20-22', '23-25'])
print(f"rows: A {int((F.era == 'A').sum())}, B {int((F.era == 'B').sum())}")
MODELS = {'M1 logistic': lambda: make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=1000)),
          'M2 boosting': lambda: HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, max_iter=200, l2_regularization=1.0, random_state=0)}
rng = np.random.default_rng(98)


def evaluate(train, test, fe, t, label):
    out = {}
    for name, mk in MODELS.items():
        m = mk().fit(train[fe], train[f'y{t}']); p = m.predict_proba(test[fe])[:, 1]
        auc = roc_auc_score(test[f'y{t}'], p)
        dr = np.where(p > 0.53, 1, np.where(p < 0.47, -1, 0)); X = test.assign(dr=dr)[dr != 0]
        X = X.assign(net=X.dr * X[f'r{t}'] - X[f'cost{t}'])
        tt = stats.ttest_1samp(X.net, 0); p1 = tt.pvalue / 2 if tt.statistic > 0 else 1 - tt.pvalue / 2
        sims = [((rng.choice([-1, 1], len(X)) * X[f'r{t}']) - X[f'cost{t}']).mean() for _ in range(1000)]
        subs = X.groupby('sub', observed=True).net.mean().round(2).to_dict()
        usd = (X.net / 1e4 * X[f'ep{t}'] * 2)
        daily_usd = usd.reindex(test.index, fill_value=0.0)
        out[name] = p1
        print(f"[{label}] T{t} {name}: AUC {auc:.3f} | trades {len(X)} ({len(X) / max(1, test.day.dt.year.nunique()):.0f}/yr) | net {X.net.mean():+.2f} bp p1 {p1:.3f} "
              f"| placebo95 {np.percentile(sims, 95):+.2f} | by sub {subs} | $/trade {usd.mean():+.2f}, $/day {daily_usd.mean():+.2f}, daily SR {daily_usd.mean() / daily_usd.std():+.3f}")
    return out


print('\n--- Sanity check inside era A: train 2013-2016, test 2017-2019 ---')
a = F[F.era == 'A']
for t, fe in ((1, FE1), (2, FE2)):
    evaluate(a[a.day.dt.year <= 2016], a[a.day.dt.year >= 2017], fe, t, 'A->A')
print('\n--- ONE-SHOT CROSS-ERA: train 2013-2019 (CFD), test 2020-2025 (MNQ) ---')
ps = {}
b = F[F.era == 'B']
for t, fe in ((1, FE1), (2, FE2)):
    for k, v in evaluate(a, b, fe, t, 'A->B').items(): ps[f'T{t} {k}'] = v
h = multipletests(list(ps.values()), method='holm')[1]
print('\nHolm:', dict(zip(ps.keys(), h.round(4))))
