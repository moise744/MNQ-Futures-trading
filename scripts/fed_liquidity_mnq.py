"""Fed net liquidity -> MNQ, per reports/PREREG_FED_LIQUIDITY_V23_28.md. Discovery MNQ 2020-2025; S2 not fetched/used.
First-known: RRP day d 13:15 ET (use 13:30 bar); TGA day d published business day d+1 16:00 ET; WALCL Wednesday level released Thursday 16:30 ET."""
import pickle
import numpy as np, pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
NY = 'America/New_York'
bd = pd.offsets.BDay()
R = pd.read_csv('data/fed_liquidity/rrp.csv', parse_dates=['date']).set_index('date').rrp / 1e9
T = pd.read_csv('data/fed_liquidity/tga_raw.csv', parse_dates=['record_date'])
T = T[T.account_type.isin(['Federal Reserve Account', 'Treasury General Account (TGA)', 'Treasury General Account (TGA) Closing Balance'])]
T['bal'] = pd.to_numeric(T.close_today_bal, errors='coerce').fillna(pd.to_numeric(T.open_today_bal, errors='coerce'))
T = T.dropna(subset=['bal']).groupby('record_date').bal.first() / 1e3            # $mn -> $bn
import os
if os.path.getsize('data/fed_liquidity/walcl.csv') > 0:
    W = pd.read_csv('data/fed_liquidity/walcl.csv'); W.columns = ['date', 'walcl']; W['date'] = pd.to_datetime(W.date)
    W = W.set_index('date').walcl.astype(float) / 1e3                             # $mn -> $bn
else:   # DISCLOSED DEVIATION (v23.28): FRED/Fed unreachable 2026-10-01 -> WALCL BLOCKED; NL = -(TGA + RRP) only
    print('WARNING: WALCL unavailable -> net liquidity uses TGA + RRP only (disclosed deviation)')
    W = pd.Series(0.0, index=pd.date_range('2019-01-02', '2025-12-31', freq='W-WED'))
# first-known timestamps (dates at which the value becomes usable for a decision at 09:30 of that date or later)
rrp_known_open = pd.Series(R.values, index=R.index + bd)                          # usable from next session's open
tga_known_open = pd.Series(T.values, index=T.index + 2 * bd)                     # published d+1 16:00 -> usable d+2 open
wal_known_open = pd.Series(W.values, index=W.index + 2 * bd)                     # Wed level, Thu 16:30 -> Fri open
def asof(s, d): x = s[s.index <= d]; return x.iloc[-1] if len(x) else np.nan
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
keys = sorted(k for k in D if pd.Timestamp('2020-01-01').date() <= k < pd.Timestamp('2026-01-01').date())
nl = {}
for k in keys:
    d = pd.Timestamp(k); nl[d] = asof(wal_known_open, d) - asof(tga_known_open, d) - asof(rrp_known_open, d)
NL = pd.Series(nl)
rows = []
for i, k in enumerate(keys):
    d = pd.Timestamp(k); g = D[k]; c = g.close
    c1330 = c.get(pd.Timestamp(f'{k} 13:30', tz=NY)); c1559 = c.get(pd.Timestamp(f'{k} 15:59', tz=NY))
    nl5 = NL[d] - NL.iloc[i - 5] if i >= 5 else np.nan
    drrp = (R.get(d, np.nan) - asof(R, d - pd.Timedelta(days=1))) if d in R.index else np.nan
    on = (D[keys[i + 1]].open.iloc[0] - c.iloc[-1]) if i + 1 < len(keys) else np.nan
    nl5_eod = (asof(pd.Series(W.values, index=W.index + bd), d) - asof(pd.Series(T.values, index=T.index + bd), d) - R.get(d, asof(R, d))) - NL.iloc[i - 5] if i >= 5 else np.nan
    rows.append(dict(day=d, drrp=drrp, nl5=nl5, nl5_eod=nl5_eod, aft=(c1559 - c1330) if c1330 and c1559 else np.nan,
                     rth=c.iloc[-1] - g.open.iloc[0], on=on))
X = pd.DataFrame(rows); X['half'] = np.where(X.day.dt.year <= 2022, 'H1', 'H2')
X['drrp_z'] = X.drrp / X.drrp.shift(1).rolling(60, min_periods=40).std()
print('sessions', len(X), '| NL level range $bn', round(NL.min()), round(NL.max()))
ps = []
for lab, a, b, pred in [('L1 dRRP_z -> 13:30-close', 'drrp_z', 'aft', -1), ('L2 NL5 -> RTH', 'nl5', 'rth', 1), ('L3 NL5(eod) -> overnight', 'nl5_eod', 'on', 1)]:
    Z = X.dropna(subset=[a, b]); r = stats.spearmanr(Z[a], Z[b]); ps.append(r.pvalue)
    m = sm.OLS(Z[b], sm.add_constant((Z[a] - Z[a].mean()) / Z[a].std())).fit(cov_type='HAC', cov_kwds={'maxlags': 5})
    print(f'{lab} (pred {pred:+d}): rho {r.correlation:+.3f} p {r.pvalue:.3f} | HAC coef/SD {m.params.iloc[1]:+.2f} p {m.pvalues.iloc[1]:.3f} | halves',
          {h: round(stats.spearmanr(g[a], g[b]).correlation, 3) for h, g in Z.groupby('half')},
          '| years', {y: round(stats.spearmanr(g[a], g[b]).correlation, 2) for y, g in Z.groupby(Z.day.dt.year)}, f'n {len(Z)}')
print('Holm:', np.round(multipletests(ps, method='holm')[1], 3))
X.to_csv('reports/fed_liquidity_sessions.csv', index=False)
