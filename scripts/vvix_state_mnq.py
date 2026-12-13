"""VVIX beyond VIX -> next MNQ session, per reports/PREREG_VVIX_STATE_V23_38.md. MNQ 2020-2025 only."""
import pickle
import numpy as np, pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
V = pd.read_csv('data/cboe/vvix_history.csv'); V['DATE'] = pd.to_datetime(V.DATE, format='%m/%d/%Y'); V = V.set_index('DATE').VVIX.astype(float)
X = pd.read_csv('data/external_macro/fred_vixcls.csv', parse_dates=['observation_date']); X['VIXCLS'] = pd.to_numeric(X.VIXCLS, errors='coerce')
X = X.dropna().set_index('observation_date').VIXCLS
S = pd.concat([V.rename('vvix'), X.rename('vix')], axis=1).dropna(); S = S[S.index >= '2017-01-01']
S['dvv'] = np.log(S.vvix).diff(); S['dv'] = np.log(S.vix).diff(); S['ratio'] = S.vvix / S.vix
res = pd.Series(np.nan, index=S.index)
for i in range(251, len(S)):
    w = S.iloc[i - 250:i].dropna()
    b = np.polyfit(w.dv, w.dvv, 1); res.iloc[i] = S.dvv.iloc[i] - np.polyval(b, S.dv.iloc[i])
S['res'] = res; S['rz'] = (S.ratio - S.ratio.shift(1).rolling(250).mean()) / S.ratio.shift(1).rolling(250).std()
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
keys = sorted(k for k in D if pd.Timestamp('2020-01-01').date() <= k < pd.Timestamp('2026-01-01').date())
rows = []
for i in range(1, len(keys)):
    d0 = pd.Timestamp(keys[i - 1])
    if d0 not in S.index or not np.isfinite(S.at[d0, 'res']): continue
    g0, g1 = D[keys[i - 1]], D[keys[i]]
    rows.append(dict(day=pd.Timestamp(keys[i]), res=S.at[d0, 'res'], rz=S.at[d0, 'rz'], w0=g1.open.iloc[0] - g0.close.iloc[-1], w1=g1.close.iloc[-1] - g1.open.iloc[0]))
Y = pd.DataFrame(rows).dropna(); Y['half'] = np.where(Y.day.dt.year <= 2022, 'H1', 'H2')
print('sessions', len(Y))
ps, labs = [], []
for st in ('res', 'rz'):
    for w in ('w0', 'w1'):
        r = stats.spearmanr(Y[st], Y[w]); ps.append(r.pvalue); labs.append(f'{st}->{w}')
        m = sm.OLS(Y[w], sm.add_constant((Y[st] - Y[st].mean()) / Y[st].std())).fit(cov_type='HAC', cov_kwds={'maxlags': 5})
        print(f'{st} -> {w}: rho {r.correlation:+.3f} p {r.pvalue:.3f} | HAC {m.params.iloc[1]:+.2f}/SD p {m.pvalues.iloc[1]:.3f} | halves',
              {h: round(stats.spearmanr(g[st], g[w]).correlation, 3) for h, g in Y.groupby('half')},
              '| years', {y: round(stats.spearmanr(g[st], g[w]).correlation, 2) for y, g in Y.groupby(Y.day.dt.year)})
print('Holm:', dict(zip(labs, np.round(multipletests(ps, method='holm')[1], 3))))
for st in ('res', 'rz'):
    h1 = Y[Y.half == 'H1']; sg = np.sign(stats.spearmanr(h1[st], h1.w1).correlation); net = sg * np.sign(Y[st]) * Y.w1 - 1.5
    print(f'trade {st}/W1 (sign {sg:+.0f} from H1): H1 {net[Y.half == "H1"].mean():+.1f} | H2 {net[Y.half == "H2"].mean():+.1f} (p {stats.ttest_1samp(net[Y.half == "H2"], 0).pvalue:.3f})')
