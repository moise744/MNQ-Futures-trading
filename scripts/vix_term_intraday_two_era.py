"""v23.86 per reports/PREREG_VIX_TERM_INTRADAY_TWO_ERA_V23_86.md"""
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
src = open('scripts/implied_correlation_two_era.py').read().split("C = pd.read_csv")[0]; exec(src)     # builds S (sessions both eras)
def cboe(n): x = pd.read_csv(f'data/cboe/{n}_History.csv'); x['DATE'] = pd.to_datetime(x.DATE); return x.set_index('DATE').CLOSE.astype(float)
R = (cboe('VIX') / cboe('VIX3M')).dropna(); rk = R.copy(); rk.index = rk.index + pd.Timedelta(hours=16, minutes=15)
S['ratio'] = [rk[rk.index < d + pd.Timedelta(hours=9, minutes=30)].iloc[-1] if (rk.index < d + pd.Timedelta(hours=9, minutes=30)).any() else np.nan for d in S.day]
S = S.dropna(subset=['ratio']).copy(); S['net'] = S.rth - S.cost
S['sub'] = pd.cut(S.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
src_day = rk[rk.index < S.day.iloc[100] + pd.Timedelta(hours=9, minutes=30)].index[-1]; print('boundary', S.day.iloc[100].date(), '<- ratio of', src_day.date())
E = S[S.ratio >= 1.0]; t = stats.ttest_1samp(E.net, 0); p1 = t.pvalue / 2 if t.statistic > 0 else 1.0
print(f"T1 n {len(E)} ({len(E) / len(S):.1%} of days) net {E.net.mean():+.2f} bp median {E.net.median():+.2f} win {(E.net > 0).mean():.2f} p1 {p1:.3f}")
print('   by sub', E.groupby('sub', observed=True).net.agg(['mean', 'count']).round(2).to_dict('index'))
print('   by year', E.groupby(E.day.dt.year).net.agg(['mean', 'count']).round(1).to_dict('index'))
rho, p = stats.spearmanr(S.ratio, S.rth); p2 = p / 2 if rho > 0 else 1.0
print(f"T2 rho {rho:+.4f} p1 {p2:.4f} by sub {({k: round(stats.spearmanr(g.ratio, g.rth)[0], 3) for k, g in S.groupby('sub', observed=True)})}")
print('Holm', multipletests([p1, p2], method='holm')[1].round(3))
C = pd.read_csv('data/cboe_corr/COR3M.csv'); C['DATE'] = pd.to_datetime(C.DATE); C = C.set_index('DATE').CLOSE.astype(float)
Z = (C - C.shift(1).rolling(250, min_periods=200).mean()) / C.shift(1).rolling(250, min_periods=200).std()
j = pd.concat([R, Z], axis=1).dropna(); print('overlap: corr(VIX/VIX3M, COR3M z) daily', round(j.corr().iloc[0, 1], 2))
