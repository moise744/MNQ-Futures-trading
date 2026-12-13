"""v23.170 per reports/PREREG_BTC_PRE_FUNDING_FLOW_V23_170.md."""
import numpy as np, pandas as pd
from scipy import stats
B = pd.read_pickle('data/btc_binance/btcusdt_perp_1m_2020_2025.pkl'); B.index = pd.to_datetime(B.ms, unit='ms', utc=True)
B = B[~B.index.duplicated()].sort_index(); o, c, idx = B.open.to_numpy(), B.close.to_numpy(), B.index
F = pd.read_csv('data/btc_funding/btcusdt_funding_2019_2025.csv'); F['ts'] = pd.to_datetime(F.ts, utc=True, format='ISO8601').dt.floor('h')
F = F.drop_duplicates('ts').set_index('ts').sort_index()
F['prev'] = F.rate.shift(1)                                                  # known at the previous settlement
F['hi'] = F.prev.shift(1).rolling(270, min_periods=90).quantile(2 / 3); F['lo'] = F.prev.shift(1).rolling(270, min_periods=90).quantile(1 / 3)
print('boundary: settlements', len(F), '| hours', sorted(F.index.hour.unique().tolist())[:6], '| median rate', F.rate.median(), '| bars', len(B), idx.min(), idx.max())


def win(t0, t1):
    i0 = idx.searchsorted(t0); i1 = idx.searchsorted(t1)
    if i0 >= len(idx) or i1 >= len(idx) or idx[i0] != t0 or idx[i1] != t1: return np.nan
    return (c[i1] / o[i0] - 1) * 1e4


def run(offset_h=0):
    rows = []
    for T, r in F.iterrows():
        if T < pd.Timestamp('2020-01-01', tz='UTC') or T > pd.Timestamp('2025-12-31', tz='UTC') or np.isnan(r.hi): continue
        s = -1 if r.prev > r.hi else (1 if r.prev < r.lo else 0)
        if s == 0: continue
        Tx = T + pd.Timedelta(hours=offset_h)
        pre = win(Tx - pd.Timedelta(minutes=30), Tx - pd.Timedelta(minutes=1)); post = win(Tx, Tx + pd.Timedelta(minutes=29))
        if np.isnan(pre): continue
        rows.append(dict(T=Tx, side=s, gross=s * pre, post=-s * post, hour=Tx.hour))
    D = pd.DataFrame(rows); D['net'] = D.gross - 10.0; D['net_maker'] = D.gross - 4.0; return D


D = run(0)
t_ = stats.ttest_1samp(D.net, 0); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
h = np.where(D['T'].dt.year <= 2022, '20-22', '23-25'); hm = D.groupby(h).net.mean()
rng = np.random.default_rng(170); g = D.gross.values / D.side.values
sims = [(rng.choice([-1, 1], len(D)) * g - 10.0).mean() for _ in range(1000)]
print(f"PRIMARY: trades {len(D)} | gross {D.gross.mean():+.2f} bp | net (taker 10 bp) {D.net.mean():+.2f}, one-sided p {p1:.4f} | maker-cost net {D.net_maker.mean():+.2f} | halves {hm.round(2).to_dict()} | placebo95 {np.percentile(sims, 95):+.2f}")
print(f"  PASS {bool(D.net.mean() > 0 and p1 < .05 and (hm > 0).all() and D.net.mean() > np.percentile(sims, 95))}")
print('  gross by side (short=high funding, long=low):', D.groupby('side').gross.mean().round(2).to_dict(), '| by hour:', D.groupby('hour').gross.mean().round(2).to_dict())
print('  gross by year:', D.groupby(D['T'].dt.year).gross.mean().round(2).to_dict())
print(f"  post-settlement rebound (T -> T+29m, opposite side) gross {D.post.mean():+.2f} bp")
P = run(4); print(f"FALSIFICATION (4 h away from settlement): trades {len(P)}, gross {P.gross.mean():+.2f} bp, halves {P.groupby(np.where(P['T'].dt.year <= 2022, 'a', 'b')).gross.mean().round(2).to_dict()}")
D.to_csv('reports/btc_pre_funding_v23_170.csv', index=False)
