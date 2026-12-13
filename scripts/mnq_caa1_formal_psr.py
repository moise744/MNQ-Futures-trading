"""One-off PSR computation for the MNQ_CAA1 formal pre-registration
(continuation-after-absorption), using real point-value, net-of-cost
returns per event ("bet") -- RESEARCH_RULES.md 0.5/Sec II.5's own "report PSR
first" standard. Not a new Discovery-phase screen; reuses the exact
frozen construction from v22.6-v22.10 unmodified.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.deflated_sharpe import probabilistic_sharpe_ratio, sharpe_ratio
from mnq_absorption_near_objective_level_evidence_gathering import (
    HIGH_VOLUME_TERCILE,
    compute_vol_ratio,
    find_absorption_tests,
)
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    to_rth,
)

HORIZON = 15
ASSUMED_ROUNDTURN_COST_POINTS = 1.5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def point_returns(rth_full, events):
    closes = rth_full["close"]
    idx_pos = {ts: i for i, ts in enumerate(rth_full.index)}
    n = len(rth_full)
    out = []
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + HORIZON >= n:
            continue
        entry_price = closes.iloc[pos]
        exit_price = closes.iloc[pos + HORIZON]
        pts = (exit_price - entry_price) * row["test_dir"]
        out.append(pts)
    return np.array(out)


def report(label, pts):
    net = pts - ASSUMED_ROUNDTURN_COST_POINTS
    sr_gross = sharpe_ratio(pts.tolist())
    sr_net = sharpe_ratio(net.tolist())
    psr_gross = probabilistic_sharpe_ratio(pts.tolist(), benchmark_sharpe=0.0)
    psr_net = probabilistic_sharpe_ratio(net.tolist(), benchmark_sharpe=0.0)
    print(f"\n{label} (n={len(pts)}):")
    print(f"  GROSS: per-bet Sharpe={sr_gross:.4f}, skew={psr_gross.skewness:.3f}, "
          f"kurt(excess)={psr_gross.kurtosis:.3f}, PSR(vs 0)={psr_gross.psr:.4f}")
    print(f"  NET  : per-bet Sharpe={sr_net:.4f}, skew={psr_net.skewness:.3f}, "
          f"kurt(excess)={psr_net.kurtosis:.3f}, PSR(vs 0)={psr_net.psr:.4f}")


def main():
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    for start, end, label in [(DEV_START, DEV_END, "DEVELOPMENT"), (VAL_START, VAL_END, "VALIDATION"),
                               ("2020-01-01", "2025-12-31", "POOLED (reference)")]:
        raw_block = rth[(rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())]
        vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
        block = find_absorption_tests(raw_block, vol_thresh)
        events = block[block["test_dir"] != 0]
        pts = point_returns(rth, events)
        report(label, pts)


if __name__ == "__main__":
    main()
