"""MNQ_MDEHV1 live-implementability check (analogue of v22.227 for CAA1): the research construction uses TWO whole-block quantiles that are not
knowable in real time -- (1) the z-score decile cut-offs, computed within each dev/validation block, and (2) the HIGH-volume tercile cut-off, computed
among all events of the block. Verify a genuinely CAUSAL version reproduces the edge:
  extreme_t  : z_t <= q10 or >= q90 of the EXPANDING history of z through t-1 (min 250 days);
  HIGH-volume: vol_z_t >= the 2/3-quantile of vol_z among PAST causal events only (min 15 past events);
  trade      : fade the 3-day move at the day's RTH close, hold 3 sessions, exit at the 3rd following close (as the original), gross points, net of 1.5pt.
Reported: original (block-quantile) vs causal, dev 2020-22 / validation 2023-25 / pooled, n, mean net points, win rate, block-bootstrap p."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import pandas as pd
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_multiday_extreme_move_mae_mfe import build_daily_hilo
from mnq_multiday_extreme_move_reversal_evidence_gathering import build_daily_closes, build_signal
from mnq_multiday_extreme_move_volume_conditioning_evidence_gathering import build_daily_volume, build_volume_zscore

HOLD = 3
COST = 1.5
full = load_continuous_front_month(roll_adjust=True)
rth = to_rth(full)
close = build_daily_closes(rth)
hilo = build_daily_hilo(rth)
sig = build_signal(close)
vz = build_volume_zscore(build_daily_volume(rth))
z = sig['z']
pos = {ts: i for i, ts in enumerate(hilo.index)}
n = len(hilo)


def trade(ts, direction):
    i = pos.get(ts)
    if i is None or i + HOLD >= n:
        return None
    fade = -direction
    entry = hilo['close'].iloc[i]
    exit_ = hilo['close'].iloc[i + HOLD]
    return (exit_ - entry) * fade - COST


def original(start, end):
    v = sig.loc[start:end].dropna(subset=['z'])
    lo, hi = v['z'].quantile(0.10), v['z'].quantile(0.90)
    ev = v[(v['z'] <= lo) | (v['z'] >= hi)].copy()
    ev['dir'] = np.sign(ev['z'])
    ev['vz'] = vz.reindex(ev.index)
    ev = ev.dropna(subset=['vz'])
    top = ev['vz'].quantile(2 / 3)
    ev = ev[ev['vz'] >= top]
    return [(ts, trade(ts, r['dir'])) for ts, r in ev.iterrows()]


# causal events over the whole history
zv = z.dropna()
q10 = zv.expanding(250).quantile(0.10).shift(1)
q90 = zv.expanding(250).quantile(0.90).shift(1)
past_vz = []
causal = []
for ts in zv.index:
    if pd.isna(q10.get(ts)) or pd.isna(vz.get(ts)):
        continue
    zt = zv[ts]
    if zt <= q10[ts] or zt >= q90[ts]:
        v = vz[ts]
        if len(past_vz) >= 15 and v >= np.quantile(past_vz, 2 / 3):
            causal.append((ts, trade(ts, np.sign(zt))))
        past_vz.append(v)          # appended AFTER the decision: only past events inform the threshold


def summ(lst, lo, hi):
    x = [p for ts, p in lst if p is not None and pd.Timestamp(lo) <= ts <= pd.Timestamp(hi)]
    if len(x) < 8:
        return 'n=%d too few' % len(x)
    r = block_bootstrap_mean(x, block_size=5, n_bootstrap=2000, seed=0)
    return 'n=%d mean net %+.1fpt win %.0f%% p=%.3f' % (len(x), np.mean(x), 100 * np.mean(np.array(x) > 0), r.p_value)


orig = original('2020-01-01', '2022-12-31') + original('2023-01-01', '2025-12-31')
for nm, lst in [('ORIGINAL (block quantiles, not causal)', orig), ('CAUSAL (expanding quantiles)', causal)]:
    print(nm)
    print('   dev 2020-22  ', summ(lst, '2020-01-01', '2022-12-31'))
    print('   val 2023-25  ', summ(lst, '2023-01-01', '2025-12-31'))
    print('   pooled       ', summ(lst, '2020-01-01', '2025-12-31'))
cy = pd.DataFrame([(ts, p) for ts, p in causal if p is not None], columns=['d', 'p']).set_index('d')
print('causal per-year mean net pts:', {y: round(g['p'].mean(), 1) for y, g in cy.groupby(cy.index.year) if y >= 2020}, ' n:', {y: len(g) for y, g in cy.groupby(cy.index.year) if y >= 2020})
