"""Level-controlled robustness check on the range-persistence magnitude
finding (mnq_range_persistence_short_horizon_evidence_gathering.py, a
genuine two-gate pass: both blocks p=0.0000, same sign). Mirrors the
discipline already applied to the activity-clustering-ratio classifier
(v22.1) and VPIN (v22.160): a naive positive result could simply
re-derive already-known volatility-LEVEL persistence (a session/time-
of-day effect, e.g. midday blocks are quieter than open/close blocks in
general) rather than genuine event-level clustering beyond mere level.

Controls for time-of-day LEVEL (which 30-minute slot of the RTH day a
block falls in) by demeaning both the compression indicator's own
target and the comparison population within each time-of-day bucket
before re-testing the difference.

Budget-free Discovery-phase diagnostic (RESEARCH_RULES.md Part II Sec II.12) --
NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC
ledger, 3/60 used).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_range_persistence_short_horizon_evidence_gathering import (
    BLOCK_SIZE, DEV_END, DEV_START, EXTREME_DECILE, VAL_END, VAL_START, build_signal,
)


def run_block(bars: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = bars[(bars.index >= pd.Timestamp(start, tz="America/New_York")) &
                 (bars.index <= pd.Timestamp(end, tz="America/New_York"))].copy()
    valid = block.dropna(subset=["range_z", "fwd_range"])

    # Time-of-day bucket: minutes since RTH open, floor-divided into 30-min slots.
    minutes_since_open = (valid.index.hour - 9) * 60 + (valid.index.minute - 30)
    valid["tod_bucket"] = minutes_since_open // 30

    # (1) PRIMARY unconditioned (reproduced for reference).
    threshold = valid["range_z"].quantile(EXTREME_DECILE)
    compressed = valid.loc[valid["range_z"] <= threshold, "fwd_range"]
    others = valid.loc[valid["range_z"] > threshold, "fwd_range"]
    res_raw = block_bootstrap_difference(compressed.tolist(), others.tolist(), block_size_a=BLOCK_SIZE,
                                          block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    print(f"  (1) PRIMARY unconditioned: diff={res_raw.point_estimate:+.4f}, p={res_raw.p_value:.4f} "
          f"[{'SIGNIFICANT' if res_raw.p_value < 0.05 else 'not significant'}]")

    # (2) LEVEL-CONTROLLED: demean fwd_range within each time-of-day bucket first.
    tod_means = valid.groupby("tod_bucket")["fwd_range"].transform("mean")
    valid["fwd_range_resid"] = valid["fwd_range"] - tod_means
    compressed_r = valid.loc[valid["range_z"] <= threshold, "fwd_range_resid"]
    others_r = valid.loc[valid["range_z"] > threshold, "fwd_range_resid"]
    res_ctrl = block_bootstrap_difference(compressed_r.tolist(), others_r.tolist(), block_size_a=BLOCK_SIZE,
                                           block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    print(f"  (2) LEVEL-CONTROLLED (beyond time-of-day level): diff={res_ctrl.point_estimate:+.4f}, "
          f"p={res_ctrl.p_value:.4f} [{'SIGNIFICANT' if res_ctrl.p_value < 0.05 else 'not significant'}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    bars = build_signal(rth)

    run_block(bars, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(bars, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Level-controlled robustness check, mirroring the discipline already applied to the")
    print("activity-clustering-ratio classifier (v22.1) and VPIN (v22.160).")


if __name__ == "__main__":
    main()
