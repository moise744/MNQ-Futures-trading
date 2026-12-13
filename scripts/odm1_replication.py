"""v23.106 per reports/PREREG_ODM1_REPLICATION_V23_106.md: ODM1 on the S&P 500 CFD and 3 mega-cap stock CFDs."""
import glob, pickle
import numpy as np, pandas as pd
NY = 'America/New_York'
GRID = pd.date_range('2000-01-01 09:30', '2000-01-01 15:59', freq='1min').time


def sessions(sym, start, end):
    X = []
    for f in sorted(glob.glob(f'data/dukascopy_index/{sym}/*.pkl')):
        if start <= f[-14:-4] <= end:
            X += pickle.load(open(f, 'rb'))
    X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index()
    X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY); X = X[~X.index.duplicated()]
    R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]; out = []
    for d, g in R.groupby(R.index.date):
        if len(g) < 380: continue
        g = g.copy(); g.index = g.index.time; g = g.reindex(GRID)
        c = g.c.ffill().bfill(); o = g.o.fillna(c)
        if (c.diff().abs() > 0).sum() < 200: continue                      # flat/no-quote day
        out.append(dict(day=pd.Timestamp(d), M=(c.iloc[4] / o.iloc[0] - 1) * 1e4, ep=o.iloc[5], fwd=(c.iloc[389] / o.iloc[5] - 1) * 1e4))
    return pd.DataFrame(out)


def run(T, cost):
    cut = T.M.abs().shift(1).rolling(250, min_periods=120).quantile(2 / 3)
    tr = T[T.M.abs() > cut].copy(); tr['net'] = np.sign(tr.M) * tr.fwd - cost
    return tr


rng = np.random.default_rng(106)
res = {}
for sym, cost in (('USA500IDXUSD', 1.0), ('AAPLUSUSD', 3.0), ('MSFTUSUSD', 3.0), ('NVDAUSUSD', 3.0)):
    T = sessions(sym, '2019-01-01', '2025-12-31')
    tr = run(T, cost); tr = tr[tr.day >= '2020-01-01']
    tr['half'] = np.where(tr.day.dt.year <= 2022, '20-22', '23-25')
    sims = [((rng.choice([-1, 1], len(tr)) * tr.fwd) - cost).mean() for _ in range(1000)]
    h = tr.groupby('half').net.mean()
    ok = bool((h > 0).all() and tr.net.mean() > np.percentile(sims, 95))
    res[sym] = tr
    print(f"{sym}: sessions {len(T)} trades {len(tr)} | net {tr.net.mean():+.2f} bp halves {h.round(2).to_dict()} | win {(tr.net > 0).mean():.0%} | "
          f"placebo95 {np.percentile(sims, 95):+.2f} | by year {tr.groupby(tr.day.dt.year).net.mean().round(1).to_dict()} -> PASS {ok}")
# fresh one-shot: S&P 500 CFD 2026 Jan-May (warm-up 2025)
T = sessions('USA500IDXUSD', '2025-01-01', '2026-05-31'); tr = run(T, 1.0); f = tr[tr.day >= '2026-01-01']
print(f"\nFRESH S&P 500 2026 Jan-May: trades {len(f)}, net {f.net.mean():+.2f} bp, win {(f.net > 0).mean():.0%}, by month "
      f"{f.groupby(f.day.dt.to_period('M')).net.mean().round(1).to_dict()} -> PASS {bool(f.net.mean() > 0)}")
odm = pd.read_csv('reports/odm1_trades.csv', parse_dates=['day']); odm = odm[odm.era == 'B'].set_index('day').net
spx = res['USA500IDXUSD'].set_index('day').net
days = pd.bdate_range('2020-01-02', '2025-12-31')
J = pd.DataFrame({'odm_mnq': odm, 'odm_spx': spx}).reindex(days).fillna(0)
print('daily P&L correlation MNQ ODM1 vs S&P replication:', round(J.corr().iloc[0, 1], 3))
