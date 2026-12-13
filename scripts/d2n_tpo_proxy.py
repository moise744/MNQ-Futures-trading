"""D2N-T price-only (TPO) proxy, per reports/PREREG_D2N_TPO_PROXY_V23_21.md.
usage: python scripts/d2n_tpo_proxy.py calibrate   (MNQ 2020-2025, inspected)
       python scripts/d2n_tpo_proxy.py s3          (one shot, only if calibration passed)"""
import glob, pickle, sys
import numpy as np, pandas as pd
from scipy import stats
NY = 'America/New_York'
BUCKET_BP = 5 / 15928 * 1e4          # 3.14 bp


def tpo_val(closes, open0):
    b = open0 * BUCKET_BP / 1e4
    s = pd.Series(np.floor(closes / b) * b).value_counts().sort_index()
    keys = list(s.index); cnt = s.to_numpy(); i = int(np.argmax(cnt)); lo = hi = i; acc = cnt[i]; tgt = .7 * cnt.sum()
    while acc < tgt and (lo > 0 or hi < len(keys) - 1):
        below = cnt[lo - 1] if lo > 0 else -1; above = cnt[hi + 1] if hi < len(keys) - 1 else -1
        if above >= below: hi += 1; acc += cnt[hi]
        else: lo -= 1; acc += cnt[lo]
    return keys[lo]


def sessions(days):
    """days: iterable of (date, DataFrame with o/h/l/c columns indexed by NY time, RTH only)."""
    S = []
    for day, g in days:
        if len(g) < 380: continue
        t10 = g.c.get(pd.Timestamp(f'{day} 10:00', tz=NY)); t15 = g.c.get(pd.Timestamp(f'{day} 15:59', tz=NY))
        S.append(dict(day=pd.Timestamp(day), hi=g.h.max(), lo=g.l.min(), close=g.c.iloc[-1], c10=t10, c1559=t15,
                      val=tpo_val(g.c.to_numpy(), g.o.iloc[0])))
    S = pd.DataFrame(S).sort_values('day').reset_index(drop=True)
    rng = S.hi - S.lo; S['clv'] = np.where(rng > 0, (S.close - S.lo) / rng, np.nan)
    S['sig'] = (S.close < S.val.shift(1)) & (S.clv > 1 / 3)
    S['trade_today'] = S.sig.shift(1).fillna(False).astype(bool)
    S['signal_day'] = S.day.shift(1)
    return S


mode = sys.argv[1]
if mode == 'calibrate':
    D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
    it = ((k, v.rename(columns=dict(open='o', high='h', low='l', close='c'))) for k, v in sorted(D.items())
          if pd.Timestamp('2020-01-01').date() <= k < pd.Timestamp('2026-01-01').date())
    S = sessions(it); T = S[S.trade_today].dropna(subset=['c10', 'c1559']).copy()
    T['net'] = T.c1559 - T.c10 - 1.5
    L = pd.read_csv('reports/mbo_d2n_trade_log_full_2020_2026.csv', parse_dates=['breakdown_date', 'entry_date'])
    L = L[L.entry_date < '2026-01-01']
    a = set(T.signal_day.dt.date); b = set(L.breakdown_date.dt.date)
    ov = len(a & b)
    print(f'D2N-T trades {len(T)} | D2N trades {len(L)} | overlap {ov}: {ov / len(a):.0%} of D2N-T, {ov / len(b):.0%} of D2N')
    print(f'D2N-T mean net {T.net.mean():+.1f} pt (median {T.net.median():+.1f}, win {(T.net > 0).mean():.0%}, p {stats.ttest_1samp(T.net, 0).pvalue:.3f}) | D2N mean net {L.net_pts.mean():+.1f}')
    print('D2N-T by year:', {y: (round(g.net.mean(), 1), len(g)) for y, g in T.groupby(T.day.dt.year)})
    ok = (ov / len(a) >= .5 or ov / len(b) >= .5) and T.net.mean() > 0 and T.net.mean() >= .5 * L.net_pts.mean()
    print('CALIBRATION:', 'PASS -> S3 allowed' if ok else 'FAIL -> proxy not faithful; S3 not spent')
elif mode == 's3':
    rows = []
    for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
        if f[-14:-4] < '2020-01-01': rows += pickle.load(open(f, 'rb'))
    X = pd.DataFrame(rows, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index()
    X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY); X = X[~X.index.duplicated()]
    R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]
    S = sessions(R.groupby(R.index.date))
    D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
    COST = 1.5 / np.mean([g.open.iloc[0] for k, g in D.items() if pd.Timestamp('2020-01-01').date() <= k < pd.Timestamp('2026-01-01').date()]) * 1e4
    V = S.dropna(subset=['c10', 'c1559']).copy(); V['net'] = (V.c1559 - V.c10) / V.c10 * 1e4 - COST
    T = V[V.trade_today]; B = V[~V.trade_today]
    p = stats.ttest_1samp(T.net, 0, alternative='greater').pvalue
    print(f'sessions {len(V)} | D2N-T signals {len(T)} | cost {COST:.3f} bp')
    print(f'NET bp mean {T.net.mean():+.2f} median {T.net.median():+.2f} win {(T.net > 0).mean():.2f} | one-sided p {p:.4f}')
    print('by year:', {y: (round(g.net.mean(), 1), len(g)) for y, g in T.groupby(T.day.dt.year)})
    print(f'baseline other days {B.net.mean():+.2f} bp | Welch p {stats.ttest_ind(T.net, B.net, equal_var=False).pvalue:.3f}')
    print('RESULT:', 'PASS' if (T.net.mean() > 0 and p < .05) else 'FAIL')
    T.to_csv('reports/d2n_tpo_s3_trades.csv', index=False)
