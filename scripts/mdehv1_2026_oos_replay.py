"""MDEHV1 (causal engine) on the genuinely fresh 2026 window (Jan-May, MBO-reconstructed minute bars): first true out-of-sample look at the causal rule.
Daily RTH close/volume for 2026 come from reports/_mbo_cache/flow_2026_true_ohlc.parquet (minute OHLC + trade-tape buy/sell volume); 2020-2025 from the OHLCV corpus (roll-adjusted).
The engine is fed the whole history one bar at a time, exactly as in live use; only signals dated 2026 are 'new'. Outcome: fade at the signal-day close, exit at the close 3 sessions later, net of 1.5pt."""
import sys
from datetime import date
from pathlib import Path
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from engine.live_mdehv1 import MDEHV1Engine
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_multiday_extreme_move_reversal_evidence_gathering import build_daily_closes
from mnq_multiday_extreme_move_volume_conditioning_evidence_gathering import build_daily_volume

rth = to_rth(load_continuous_front_month(roll_adjust=True))
c25, v25 = build_daily_closes(rth), build_daily_volume(rth)
c25.index = pd.to_datetime(c25.index).normalize(); v25.index = pd.to_datetime(v25.index).normalize()
m = pd.read_parquet('reports/_mbo_cache/flow_2026_true_ohlc.parquet')
m['ts'] = pd.to_datetime(m['minute'], utc=True) if not str(m['minute'].dtype).startswith('int') else pd.to_datetime(m['minute'], unit='ns', utc=True)
print('minute col sample:', m['minute'].iloc[0], m['ts'].iloc[0])
m = m.set_index('ts').sort_index()
ny = m.index.tz_convert('America/New_York')
mask = (ny.time >= pd.Timestamp('09:30').time()) & (ny.time <= pd.Timestamp('15:59').time())
r = m.loc[mask].copy(); r['d'] = ny[mask].date
g = r.groupby('d')
c26 = g['close'].last(); v26 = (g['buy_vol'].sum() + g['sell_vol'].sum())
c26.index = pd.to_datetime(c26.index); v26.index = pd.to_datetime(v26.index)
print('2026 daily bars:', len(c26), c26.index.min().date(), c26.index.max().date())
print('daily close jumps > 3% in 2026:', [(d.date(), round(x * 100, 1)) for d, x in c26.pct_change().items() if abs(x) > 0.03])
print('2025 last close %.1f vs 2026 first close %.1f;  median daily volume 2025 %.0f vs 2026 %.0f' % (c25.iloc[-1], c26.iloc[0], v25.iloc[-60:].median(), v26.median()))
close = pd.concat([c25, c26]); vol = pd.concat([v25, v26])
close = close[~close.index.duplicated()].sort_index(); vol = vol.reindex(close.index)
e = MDEHV1Engine(); sigs = []
for ts in close.index:
    s = e.on_daily_bar(ts, close[ts], vol[ts])
    if s is not None:
        sigs.append((ts, s))
pos = {ts: i for i, ts in enumerate(close.index)}
rows = []
for ts, s in sigs:
    i = pos[ts]
    if i + 3 < len(close):
        rows.append((ts, s.direction, (close.iloc[i + 3] - close.iloc[i]) * s.direction - 1.5))
D = pd.DataFrame(rows, columns=['d', 'dir', 'net_pts']).set_index('d')
print('\nall causal signals: %d ; in 2026 (fresh): %d' % (len(D), (D.index.year == 2026).sum()))
f = D[D.index.year == 2026]
print(f.round(1).to_string())
if len(f):
    print('FRESH 2026: n=%d mean net %+.1f pt  win %.0f%%  total $%.0f (1 contract)' % (len(f), f.net_pts.mean(), 100 * (f.net_pts > 0).mean(), (f.net_pts * 2).sum()))
h = D[D.index.year <= 2025]
print('2020-2025 (reference): n=%d mean net %+.1f pt win %.0f%%' % (len(h), h.net_pts.mean(), 100 * (h.net_pts > 0).mean()))
