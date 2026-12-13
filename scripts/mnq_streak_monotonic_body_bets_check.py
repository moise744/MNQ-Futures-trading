"""Follow-up to mnq_streak_monotonic_body_replication_and_mae_mfe.py
(RESEARCH_RULES.md v22.76). Per Part I Sec 14's own "bets, not raw event count"
standard: collapses closely-spaced same-direction streak-reversal events
into non-overlapping bets (a new bet starts whenever the direction
changes, or more than HORIZON_MIN minutes have elapsed since the last
kept event's own timestamp) and re-checks significance on the reduced,
non-overlapping sample -- addressing the disclosed high-frequency/
independence concern directly rather than leaving it open.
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
    events = marked[(marked["streak_dir"] != 0) & (marked["streak_shape"].isin(["accelerating", "decelerating"]))].copy()
    log_close = np.log(marked["close"])
    fwd = log_close.shift(-HORIZON_MIN) - log_close
    events = events.loc[fwd.reindex(events.index).dropna().index]
    events["fwd_signed"] = fwd.reindex(events.index) * events["streak_dir"]

    idx = events.index
    dirs = events["streak_dir"].to_numpy()
    bet_ids = np.zeros(len(events), dtype=int)
    cur_bet = 0
    last_kept_time, last_kept_dir = None, None
    for i in range(len(events)):
        t, d = idx[i], dirs[i]
        if last_kept_time is None or d != last_kept_dir or (t - last_kept_time) > pd.Timedelta(minutes=HORIZON_MIN):
            cur_bet += 1
            last_kept_time, last_kept_dir = t, d
        bet_ids[i] = cur_bet
    events["bet_id"] = bet_ids
    bets = events.groupby("bet_id")["fwd_signed"].first()

    print(f"  raw events={len(events):,}, n_bets={len(bets):,} (reduction factor {len(events)/len(bets):.2f}x)")
    res = block_bootstrap_mean(bets.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  bets-based significance: mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")


if __name__ == "__main__":
    main()
