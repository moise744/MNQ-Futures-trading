"""MNQ_CAA1 + LOW-overnight-range filter (causal, live thresholds) on the genuinely fresh 2026 window (Jan-May, MBO-reconstructed minute bars).
Same pipeline and rules as scripts/mnq_caa1_filtered_daily_weekly_monthly_pnl.py (15-min exit, 276.04pt catastrophic stop, 1.5pt cost), run over
2020-2025 (roll-adjusted corpus) + 2026 (reconstructed minute OHLC, volume = trade-tape buy+sell). Only 2026 entries are 'new'.
Roll guard (disclosed): any 2026 RTH day whose open gaps > 1.5% from the prior RTH close is excluded from events (possible contract-roll seam)."""
import sys
from pathlib import Path
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from engine.live_signals import find_absorption_tests_causal, mnq_caa1_causal_orange_threshold, mnq_caa1_causal_vol_threshold
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_range_rth_volatility_evidence_gathering import build_daily_overnight_range
from mnq_caa1_filtered_daily_weekly_monthly_pnl import simulate_trades

full = load_continuous_front_month(roll_adjust=True)
print('corpus index tz:', full.index.tz, 'cols:', list(full.columns))
m = pd.read_parquet('reports/_mbo_cache/flow_2026_true_ohlc.parquet')
ts = pd.to_datetime(m['minute'], utc=True)
m26 = pd.DataFrame({'open': m['open'].values, 'high': m['high'].values, 'low': m['low'].values, 'close': m['close'].values,
                    'volume': (m['buy_vol'] + m['sell_vol']).values}, index=ts).sort_index()
m26 = m26[~m26.index.duplicated()]
m26.index.name = full.index.name
for c in full.columns:
    if c not in m26.columns:
        m26[c] = np.nan
full2 = pd.concat([full, m26[full.columns]]).sort_index()
full2 = full2[~full2.index.duplicated(keep='last')]
rth = to_rth(full2)
rth['trade_date'] = rth.index.date
day_open = rth.groupby('trade_date')['open'].first(); day_close = rth.groupby('trade_date')['close'].last()
gap = (day_open / day_close.shift(1) - 1)
bad = set(d for d, g in gap.items() if pd.notna(g) and abs(g) > 0.015 and d.year == 2026)
print('2026 days excluded by roll guard (gap>1.5%):', sorted(bad))
daily_hi = rth.groupby('trade_date')['high'].max(); daily_lo = rth.groupby('trade_date')['low'].min()
ds = sorted(daily_hi.index)
prior_hi = {d: np.nan for d in ds}; prior_lo = {d: np.nan for d in ds}
for i in range(1, len(ds)):
    prior_hi[ds[i]] = daily_hi[ds[i - 1]]; prior_lo[ds[i]] = daily_lo[ds[i - 1]]
rth['prior_day_high'] = rth['trade_date'].map(prior_hi); rth['prior_day_low'] = rth['trade_date'].map(prior_lo)
vol_avg = rth['volume'].rolling(20 * 390, min_periods=390).mean().shift(1)
rth['vol_ratio'] = rth['volume'] / vol_avg
vt = mnq_caa1_causal_vol_threshold(rth['vol_ratio'])
ev = find_absorption_tests_causal(rth, vt)
orange = build_daily_overnight_range(full2, rth)
orange['orange_avg20'] = orange['overnight_range'].shift(1).rolling(20).mean()
dr = orange['overnight_range'] / orange['orange_avg20']
ot = mnq_caa1_causal_orange_threshold(dr)
ev['tdt'] = pd.to_datetime(ev['trade_date'])
ev['orr'] = ev['tdt'].map(dr); ev['orc'] = ev['tdt'].map(ot)
ev = ev[(ev['test_dir'] != 0) & ev['orr'].notna() & ev['orc'].notna() & (ev['orr'] <= ev['orc'])]
ev = ev[~ev['trade_date'].isin(bad)]
tr = simulate_trades(rth, ev).sort_values('entry_ts').reset_index(drop=True)
tr['entry_date'] = pd.to_datetime(tr['trade_date'])
f = tr[tr.entry_date.dt.year == 2026]; h = tr[tr.entry_date.dt.year <= 2025]
def line(nm, x):
    print('%-26s n=%4d  mean net %+6.2f pt  win %.1f%%  total $%8.0f  stopped %d' % (nm, len(x), x.net_pnl_pts.mean(), 100 * (x.net_pnl_pts > 0).mean(), x.net_pnl_usd.sum(), int(x.stopped_out.sum())))
line('2020-2025 reference', h)
line('2026 FRESH (Jan-May)', f)
print('2026 by month:'); print(f.groupby(f.entry_date.dt.strftime('%Y-%m')).agg(n=('net_pnl_usd', 'count'), usd=('net_pnl_usd', 'sum'), win=('net_pnl_usd', lambda s: round((s > 0).mean(), 2))).to_string())
from engine.features.significance import block_bootstrap_mean
r = block_bootstrap_mean(f.net_pnl_pts.tolist(), block_size=5, n_bootstrap=3000)
print('2026 mean net %.2f pt, block-bootstrap p=%.3f (n=%d)' % (r.point_estimate, r.p_value, len(f)))
