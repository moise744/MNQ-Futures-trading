"""Follow-up timing check to mnq_streak_monotonic_body_replication_and
_mae_mfe.py (RESEARCH_RULES.md v22.76-77). Does the monotonic-body streak-
reversal effect concentrate at a specific time of the RTH session
(opening/midday/closing), or hold evenly throughout -- matching the
diligence pattern already applied to the XAU/USD Asian-range/London-
breakout candidate's own timing check (v22.68). Informative either way,
not a rescue (the pooled result already passed cleanly).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_streak_acceleration_deceleration_evidence_gathering import build_streak_events

HORIZON_MIN = 15
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(rth: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth[(rth.index >= pd.Timestamp(start, tz=rth.index.tz)) & (rth.index <= pd.Timestamp(end, tz=rth.index.tz))]
    marked = build_streak_events(block)
    events_all = marked[(marked["streak_dir"] != 0) & (marked["streak_shape"].isin(["accelerating", "decelerating"]))].copy()
    events_all["rth_time"] = events_all.index.time

    log_close = np.log(marked["close"])
    fwd = log_close.shift(-HORIZON_MIN) - log_close

    windows = [
        ("OPENING (09:30-10:30)", pd.Timestamp("09:30").time(), pd.Timestamp("10:30").time()),
        ("MIDDAY (10:30-14:30)", pd.Timestamp("10:30").time(), pd.Timestamp("14:30").time()),
        ("CLOSING (14:30-16:00)", pd.Timestamp("14:30").time(), pd.Timestamp("16:00").time()),
    ]
    for name, t_lo, t_hi in windows:
        events = events_all[(events_all["rth_time"] >= t_lo) & (events_all["rth_time"] < t_hi)]
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = (sub_fwd * e["streak_dir"]).tolist()
        if len(signed) < 20:
            print(f"  {name}: too few events ({len(signed)}), skipping")
            continue
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else "n.s."
        lean = "REVERSAL" if res.point_estimate < 0 else "CONTINUATION"
        print(f"  {name}: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nTiming-concentration check (not a rescue -- pooled result already passed)")
    print("=" * 78)


if __name__ == "__main__":
    main()
