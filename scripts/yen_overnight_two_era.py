"""v23.89 per reports/PREREG_YEN_OVERNIGHT_STATE_TWO_ERA_V23_89.md"""
import sys, os, numpy as np, pandas as pd, datetime as dt
import statsmodels.api as sm
from scipy import stats
from statsmodels.stats.multitest import multipletests
sys.path.insert(0, 'xauusd-dukascopy-downloader'); from dukascopy import decode_candle_file
exec(open('scripts/implied_correlation_two_era.py').read().split("C = pd.read_csv")[0])        # S: sessions, with 'on' = gap (bp)
RAW = 'xauusd-dukascopy-downloader/data/raw/USDJPY'
cache = {}
def fx_day(d):
    if d in cache: return cache[d]
    f = f'{RAW}/{d.year}/{d.month - 1:02d}/{d.day:02d}/BID_candles_min_1.bi5'
    s = None
    if os.path.exists(f) and os.path.getsize(f) > 0:
        rows = decode_candle_file(open(f, 'rb').read(), d, 1000)
        s = pd.Series({pd.Timestamp(c.timestamp).tz_convert(NY): c.close for c in rows})
    cache[d] = s; return s
def fx_at(ts):
    for d in {ts.tz_convert('UTC').date()}:
        s = fx_day(d)
        if s is None: return np.nan
        x = s[s.index <= ts]; return x.iloc[-1] if len(x) and (ts - x.index[-1]) < pd.Timedelta(minutes=10) else np.nan
days = list(S.day)
y = []
for i, d in enumerate(days):
    if i == 0: y.append(np.nan); continue
    a = fx_at(pd.Timestamp(f'{days[i - 1].date()} 15:59', tz=NY)); b = fx_at(pd.Timestamp(f'{d.date()} 09:29', tz=NY))
    y.append(np.log(b / a) * 1e4 if a and b else np.nan)
S['y'] = y; print('USDJPY coverage', S.y.notna().mean().round(3), '| sample prices', [round(fx_at(pd.Timestamp('2016-03-15 09:29', tz=NY)), 3), round(fx_at(pd.Timestamp('2024-08-05 09:29', tz=NY)), 3)])
S['z'] = S.y / S.y.shift(1).rolling(250, min_periods=120).std()
S = S.dropna(subset=['z', 'on']).copy(); S['sub'] = pd.cut(S.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
print('corr(yen z, index gap)', round(S.z.corr(S.on), 3))
rho, p = stats.spearmanr(S.z, S.rth); p1 = p / 2 if rho > 0 else 1.0
print(f"Y1 n {len(S)} rho {rho:+.4f} p1 {p1:.4f} | by sub {({k: round(stats.spearmanr(g.z, g.rth)[0], 3) for k, g in S.groupby('sub', observed=True)})}")
def hac(g): m = sm.OLS(g.rth, sm.add_constant(g[['z', 'on']])).fit(cov_type='HAC', cov_kwds={'maxlags': 5}); return m.params.z, m.pvalues.z
c, pz = hac(S); p2 = pz / 2 if c > 0 else 1.0
print(f"Y2 z coef {c:+.2f} bp/SD p1 {p2:.4f} | by sub {({k: round(hac(g)[0], 2) for k, g in S.groupby('sub', observed=True)})}")
print('Holm', multipletests([p1, p2], method='holm')[1].round(3))
