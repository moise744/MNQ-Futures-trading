"""CAA1-C (CAA1-filtered on Dukascopy USATECH CFD bars with broker quote volume), per reports/PREREG_CAA1_CFD_PROXY_V23_36.md.
usage: python scripts/caa1_cfd_proxy.py calibrate   (2020 only)
       python scripts/caa1_cfd_proxy.py s3          (2012-2019, one shot, only after a calibration PASS)"""
import glob, pickle, sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, '.')
from engine.live_signals import find_absorption_tests_causal, mnq_caa1_causal_vol_threshold, mnq_caa1_causal_orange_threshold
NY = 'America/New_York'


def load_cfd(y0, y1):
    rows = []
    for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
        if str(y0) <= f[-14:-10] <= str(y1): rows += pickle.load(open(f, 'rb'))
    X = pd.DataFrame(rows, columns=['ts', 'open', 'high', 'low', 'close', 'volume']).set_index('ts').sort_index()
    X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY); return X[~X.index.duplicated()]


def caa1c(full):
    rth = full.between_time('09:30', '15:59'); rth = rth[rth.index.dayofweek < 5].copy()
    cnt = rth.groupby(rth.index.date).size(); good = set(cnt[cnt >= 380].index)
    rth = rth[[d in good for d in rth.index.date]]; rth['trade_date'] = rth.index.date
    hi = rth.groupby('trade_date').high.max(); lo = rth.groupby('trade_date').low.min(); ds = sorted(hi.index)
    rth['prior_day_high'] = rth.trade_date.map({ds[i]: hi[ds[i - 1]] for i in range(1, len(ds))})
    rth['prior_day_low'] = rth.trade_date.map({ds[i]: lo[ds[i - 1]] for i in range(1, len(ds))})
    rth['vol_ratio'] = rth.volume / rth.volume.rolling(20 * 390, min_periods=390).mean().shift(1)
    ev = find_absorption_tests_causal(rth, mnq_caa1_causal_vol_threshold(rth['vol_ratio']))
    rng = {}
    for i in range(1, len(ds)):
        w = full[(full.index > pd.Timestamp(f'{ds[i - 1]} 16:00', tz=NY)) & (full.index < pd.Timestamp(f'{ds[i]} 09:30', tz=NY))]
        rng[pd.Timestamp(ds[i])] = (w.high.max() - w.low.min()) if len(w) else np.nan
    o = pd.Series(rng).sort_index(); dr = o / o.shift(1).rolling(20).mean(); ot = mnq_caa1_causal_orange_threshold(dr)
    c = rth.close.to_numpy(); pos = {t: i for i, t in enumerate(rth.index)}
    out = []
    for t, r in ev[ev.test_dir != 0].iterrows():
        d = pd.Timestamp(r.trade_date)
        if not (np.isfinite(dr.get(d, np.nan)) and np.isfinite(ot.get(d, np.nan)) and dr[d] <= ot[d]): continue
        i = pos[t]
        if i + 15 >= len(c) or rth.trade_date.iloc[i + 15] != r.trade_date: continue
        out.append(dict(ts=t, day=d, dir=int(r.test_dir), gross_bp=r.test_dir * (c[i + 15] - c[i]) / c[i] * 1e4))
    return pd.DataFrame(out)


mode = sys.argv[1]
if mode == 'calibrate':
    T = caa1c(load_cfd(2020, 2020)); T = T[T.day.dt.year == 2020]
    L = pd.read_csv('reports/mnq_caa1_filtered_trade_log_2020_2025.csv'); L['ts'] = pd.to_datetime(L.entry_ts, utc=True).dt.tz_convert(NY)
    L = L[L.ts.dt.year == 2020]
    D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
    L['px'] = [D[t.date()].close.get(t, np.nan) if t.date() in D else np.nan for t in L.ts]; L['gross_bp'] = L.gross_pnl_pts / L.px * 1e4
    L['d'] = np.where(L.direction == 'LONG', 1, -1)
    matched = sum(1 for _, r in L.iterrows() if ((T.dir == r.d) & ((T.ts - r.ts).abs() <= pd.Timedelta(minutes=2))).any())
    a = matched / len(L)
    print(f'MNQ CAA1 2020 trades {len(L)} (mean gross {L.gross_bp.mean():+.2f} bp) | CAA1-C 2020 events {len(T)} (mean gross {T.gross_bp.mean():+.2f} bp, net {T.gross_bp.mean() - 0.942:+.2f})')
    print(f'(a) matched within 2 min, same direction: {matched}/{len(L)} = {a:.0%}')
    b = T.gross_bp.mean() > 0 and T.gross_bp.mean() >= .5 * L.gross_bp.mean()
    print('CALIBRATION:', 'PASS -> S3 allowed' if (a >= .4 and b) else 'FAIL -> proxy not faithful; S3 not spent')
elif mode == 's3':
    T = caa1c(load_cfd(2012, 2019)); T = T[T.day.dt.year <= 2019]; T['net'] = T.gross_bp - 0.942
    p = stats.ttest_1samp(T.net, 0, alternative='greater').pvalue
    print(f'S3 CAA1-C trades {len(T)} | NET bp mean {T.net.mean():+.2f} median {T.net.median():+.2f} win {(T.net > 0).mean():.2f} | one-sided p {p:.4f}')
    print('by year:', {y: (round(g.net.mean(), 2), len(g)) for y, g in T.groupby(T.day.dt.year)})
    print('RESULT:', 'PASS' if (T.net.mean() > 0 and p < .05) else 'FAIL')
    T.to_csv('reports/caa1c_s3_trades.csv', index=False)
