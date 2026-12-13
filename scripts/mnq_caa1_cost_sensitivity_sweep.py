"""MNQ_CAA1 cost-sensitivity sweep -- directly actionable in the absence
of a broker-verified cost figure (the single most concrete open item
flagged in the Stage 3 deployment-readiness document,
MNQ_CAA1_STAGE3_DEPLOYMENT_READINESS.md, Sec 4.3). Rather than wait for
an exact commission/fee/slippage figure, this computes net expectancy
and block-level significance across a RANGE of plausible round-turn
costs, and solves directly for the BREAKEVEN cost (the round-turn cost
at which mean net expectancy hits exactly zero) in each block. This
answers "how much room does the edge actually have" independent of any
single assumed number, and makes the earlier 1.5-point assumption
(v22.10) easy to re-contextualize once a real cost figure is known --
just compare it against the breakeven and the significance grid below.

Reuses the exact point-return construction from
mnq_continuation_after_absorption_cost_check.py verbatim (Part II Sec
II.8 reuse discipline) -- only the cost figure varies.

Budget-free Discovery-phase/Stage-2-adjacent analysis (RESEARCH_RULES.md Part II
Sec II.12) -- not a new hypothesis test, no additional variant budget
consumed (MNQ-OHLC ledger, 1/60 used by the already-logged MNQ_CAA1
trial).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_absorption_near_objective_level_evidence_gathering import (
    HIGH_VOLUME_TERCILE,
    compute_vol_ratio,
    find_absorption_tests,
)
from mnq_continuation_after_absorption_cost_check import compute_point_returns
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    to_rth,
)

HORIZON = 15
BLOCK_SIZE = 30
COST_GRID_POINTS = [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0]
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
POINT_VALUE_USD = 2.0


def get_events_and_returns(rth_full: pd.DataFrame, start: str, end: str) -> pd.Series:
    raw_block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    block = find_absorption_tests(raw_block, vol_thresh)
    events = block[block["test_dir"] != 0]
    return compute_point_returns(rth_full, events)


def sweep(label: str, pts: pd.Series):
    print(f"\n{'=' * 90}\n{label} (n={len(pts):,})\n{'=' * 90}")
    gross_mean = pts.mean()
    print(f"  Gross mean: {gross_mean:+.3f} pts (${gross_mean * POINT_VALUE_USD:+.2f}/contract)")
    print(f"  {'Cost (pt)':>10} {'Cost ($)':>10} {'Net mean (pt)':>15} {'Net mean ($)':>13} {'p-value':>9} {'Significant?':>13}")
    for cost in COST_GRID_POINTS:
        net = pts - cost
        res = block_bootstrap_mean(net.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "YES" if res.p_value < 0.05 else "no"
        print(f"  {cost:>10.2f} {cost * POINT_VALUE_USD:>10.2f} {res.point_estimate:>15.3f} "
              f"{res.point_estimate * POINT_VALUE_USD:>13.2f} {res.p_value:>9.4f} {sig:>13}")

    breakeven = gross_mean
    print(f"\n  BREAKEVEN round-turn cost (mean net = 0): {breakeven:.3f} points (${breakeven * POINT_VALUE_USD:.2f}/contract)")
    return breakeven


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    dev_pts = get_events_and_returns(rth, DEV_START, DEV_END)
    val_pts = get_events_and_returns(rth, VAL_START, VAL_END)
    pooled_pts = pd.concat([dev_pts, val_pts])

    dev_be = sweep(f"DEVELOPMENT block ({DEV_START}..{DEV_END})", dev_pts)
    val_be = sweep(f"VALIDATION block ({VAL_START}..{VAL_END})", val_pts)
    pooled_be = sweep("POOLED (2020-2025, for reference only)", pooled_pts)

    print(f"\n{'=' * 90}\nSummary\n{'=' * 90}")
    print(f"  Breakeven cost -- Dev: {dev_be:.2f}pt (${dev_be*POINT_VALUE_USD:.2f}), "
          f"Val: {val_be:.2f}pt (${val_be*POINT_VALUE_USD:.2f}), Pooled: {pooled_be:.2f}pt (${pooled_be*POINT_VALUE_USD:.2f})")
    print(f"  The previously-assumed 1.5pt ($3.00) cost figure sits at "
          f"{1.5/dev_be*100:.0f}% of the dev breakeven and {1.5/val_be*100:.0f}% of the validation breakeven.")
    print("\nNot a new hypothesis test -- a sensitivity characterization, directly actionable once a real")
    print("broker cost figure is known: compare it against the breakeven and the significance grid above.")


if __name__ == "__main__":
    main()
