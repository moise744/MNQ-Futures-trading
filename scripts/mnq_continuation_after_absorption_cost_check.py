"""Realistic-cost check on the continuation-after-absorption candidate
(v22.7-v22.8, PROMISING/EXPLORATORY, now also robust to parameter
perturbation), per RESEARCH_RULES.md Sec 17: an edge is never called tradable
merely because its gross statistical result is significant -- it must
survive realistic costs. This is the last outstanding item flagged in
the candidate's own report before any further escalation (e.g. toward
formal pre-registration, which would consume MNQ-OHLC variant budget --
not done here, and not decided unilaterally).

Cost assumption, stated explicitly and disclosed (engineering judgement,
Part VI communication standard -- not evidence): MNQ round-turn
commission + exchange/clearing fees are estimated at $2.50 per contract
(a representative mid-range retail futures-broker figure; actual costs
vary by broker and are not independently verified here), plus 1 tick
(0.25 index points = $0.50) of average assumed slippage on a market-
order-style fill, for a total assumed round-turn cost of $3.00 = 1.5
MNQ index points ($2/point contract multiplier). This is a deliberately
conservative (i.e. not favorable to the candidate), single, disclosed
number -- not a sensitivity sweep, since the goal here is a first-order
"does this survive realistic costs at all" check, not a full execution-
cost model (Part II Sec II.9 Stage 2 work, not undertaken here).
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
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    to_rth,
)

HORIZON = 15
BLOCK_SIZE = 30
ASSUMED_ROUNDTURN_COST_POINTS = 1.5  # $3.00 / $2 per point, see module docstring
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_point_returns(rth: pd.DataFrame, events: pd.DataFrame) -> pd.Series:
    """Real point-value forward return (not log-return) at HORIZON minutes, signed onto the
    continuation direction (same sign as the test)."""
    closes = rth["close"]
    idx_pos = {ts: i for i, ts in enumerate(rth.index)}
    n = len(rth)
    out = {}
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + HORIZON >= n:
            continue
        entry_price = closes.iloc[pos]
        exit_price = closes.iloc[pos + HORIZON]
        pts = (exit_price - entry_price) * row["test_dir"]
        out[ts] = pts
    return pd.Series(out)


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    raw_block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    block = find_absorption_tests(raw_block, vol_thresh)
    events = block[block["test_dir"] != 0]
    pts = compute_point_returns(rth_full, events)
    print(f"  n trades: {len(pts):,}")
    if len(pts) < 30:
        print("  too few trades, skipping")
        return

    gross_res = block_bootstrap_mean(pts.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    net_pts = pts - ASSUMED_ROUNDTURN_COST_POINTS
    net_res = block_bootstrap_mean(net_pts.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)

    gross_sig = "SIGNIFICANT" if gross_res.p_value < 0.05 else "not significant"
    net_sig = "SIGNIFICANT" if net_res.p_value < 0.05 else "not significant"
    win_rate = (pts > 0).mean()
    net_win_rate = (net_pts > 0).mean()

    print(f"  GROSS: mean={gross_res.point_estimate:+.3f} pts, p={gross_res.p_value:.4f} [{gross_sig}], "
          f"win_rate={win_rate:.1%}")
    print(f"  NET (assumed {ASSUMED_ROUNDTURN_COST_POINTS} pt round-turn cost): "
          f"mean={net_res.point_estimate:+.3f} pts, p={net_res.p_value:.4f} [{net_sig}], "
          f"win_rate={net_win_rate:.1%}")
    print(f"  Cost as fraction of gross mean: {ASSUMED_ROUNDTURN_COST_POINTS / gross_res.point_estimate * 100:.1f}%"
          if gross_res.point_estimate > 0 else "  Cost as fraction of gross mean: n/a (gross mean <= 0)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")
    run_block(rth, "2020-01-01", "2025-12-31", "POOLED (2020-2025, for reference only)")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print(f"Assumed round-turn cost: {ASSUMED_ROUNDTURN_COST_POINTS} points ($3.00 at $2/point), a disclosed,")
    print("deliberately conservative engineering-judgement estimate (Part VI), not independently verified.")


if __name__ == "__main__":
    main()
