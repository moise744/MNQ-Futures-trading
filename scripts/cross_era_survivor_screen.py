"""Cross-era survivor screen, per reports/PREREG_CROSS_ERA_SURVIVOR_SCREEN_V23_61.md."""
import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
NY = 'America/New_York'
def sess_from(R, o, h, l, c):
    rows = []
    for d, g in R.groupby(R.index.date):
        if len(g) < 380: continue
        cl = g[c]; t = lambda hm: cl.get(pd.Timestamp(f'{d} {hm}', tz=NY))
        rows.append(dict(day=pd.Timestamp(d), op=g[o].iloc[0], hi=g[h].max(), lo=g[l].min(), cl=cl.iloc[-1], c1030=t('10:30'), c1500=t('15:00'), c1559=t('15:59')))
    return pd.DataFrame(rows)
X = []
for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
    if f[-14:-4] < '2020-01-01': X += pickle.load(open(f, 'rb'))
X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
X = X[~X.index.duplicated()]; R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]
A = sess_from(R, 'o', 'h', 'l', 'c'); A['cost'] = 0.942
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
B = sess_from(pd.concat([g for k, g in D.items() if 2020 <= k.year <= 2025]).sort_index(), 'open', 'high', 'low', 'close'); B['cost'] = 1.5 / B.op * 1e4
def feats(S):
    S = S.sort_values('day').reset_index(drop=True); pc = S.cl.shift(1); rng = S.hi - S.lo
    S['f1'] = (S.cl / S.op - 1).shift(1); S['f2'] = (rng / rng.rolling(20).mean()).shift(1); S['f3'] = ((S.cl - S.lo) / rng).shift(1)
    S['f4'] = S.cl.shift(1) / S.cl.shift(6) - 1; S['f5'] = S.op / pc - 1; S['f6'] = (S.op - pc) / rng.shift(1)
    S['f7'] = (S.day.dt.weekday == 0).astype(float)
    S['f8'] = S.groupby(S.day.dt.to_period('M')).day.transform(lambda s: s.rank(ascending=False) <= 2).astype(float)
    S['O1'] = (S.c1559 / S.op - 1) * 1e4; S['O2'] = (S.c1030 / S.op - 1) * 1e4; S['O3'] = (S.c1559 / S.c1500 - 1) * 1e4
    return S
S = pd.concat([feats(A), feats(B)]).dropna(subset=['f2']).reset_index(drop=True); S['sub'] = pd.cut(S.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
S['era'] = np.where(S.day.dt.year <= 2019, 'A', 'B')
for f in ('f1', 'f2', 'f3', 'f4', 'f5', 'f6'):   # terciles within era
    S[f + 'q'] = S.groupby('era')[f].transform(lambda s: pd.qcut(s.rank(method='first'), 3, labels=False))
res = []
for f in ('f1', 'f2', 'f3', 'f4', 'f5', 'f6', 'f7', 'f8'):
    hi = (S[f + 'q'] == 2) if f + 'q' in S else (S[f] == 1); lo = (S[f + 'q'] == 0) if f + 'q' in S else (S[f] == 0)
    for o in ('O1', 'O2', 'O3'):
        Z = S.dropna(subset=[o]); h, l_ = Z[hi.loc[Z.index]], Z[lo.loc[Z.index]]
        diff = h[o].mean() - l_[o].mean(); p = stats.ttest_ind(h[o], l_[o], equal_var=False).pvalue
        subs = {s: h[h['sub'] == s][o].mean() - l_[l_['sub'] == s][o].mean() for s in ['12-15', '16-19', '20-22', '23-25']}
        sg = np.sign(diff)
        tr = {s: ((sg * h[h['sub'] == s][o]).sum() + (-sg * l_[l_['sub'] == s][o]).sum() - (h[h['sub'] == s].cost.sum() + l_[l_['sub'] == s].cost.sum())) /
                 max(1, len(h[h['sub'] == s]) + len(l_[l_['sub'] == s])) for s in subs}
        res.append(dict(f=f, o=o, diff=diff, p=p, **{f'd{s}': v for s, v in subs.items()}, same=all(np.sign(v) == sg for v in subs.values()), trade_all_pos=all(v > 0 for v in tr.values()), tr_min=min(tr.values())))
T = pd.DataFrame(res); T['holm'] = multipletests(T.p, method='holm')[1]
T['SURVIVOR'] = T.same & (T.holm < .05) & T.trade_all_pos
names = {'f1': 'prior RTH return', 'f2': 'prior range/ATR', 'f3': 'prior CLV', 'f4': 'prior 5d return', 'f5': 'gap', 'f6': 'gap/prior range', 'f7': 'Monday', 'f8': 'month-end 2d'}
print(f'sessions: era A {len(S[S.era == "A"])}, era B {len(S[S.era == "B"])}\n')
print('| State | Outcome | top-bottom bp | p | Holm | 12-15 | 16-19 | 20-22 | 23-25 | same sign all 4 | trade min sub-period net bp | SURVIVOR |'); print('|---|---|---|---|---|---|---|---|---|---|---|---|')
for x in T.sort_values('p').itertuples():
    print(f'| {names[x.f]} | {x.o} | {x.diff:+.2f} | {x.p:.3f} | {x.holm:.2f} | {x._5:+.1f} | {x._6:+.1f} | {x._7:+.1f} | {x._8:+.1f} | {"yes" if x.same else "no"} | {x.tr_min:+.2f} | {"YES" if x.SURVIVOR else ""} |')
T.to_csv('reports/cross_era_survivor_screen.csv', index=False)
