"""CPCV diagnostic (Part II Sec II.5) for MNQ_STREAK_MONOTONIC_BODY_
REVERSAL (RESEARCH_RULES.md v22.76-77-80), matching the precedent already
established for MNQ_CAA1 (v22.12): pooled 2020-2025 sample split into
chronological groups, all combinatorial 2-group paths tested for sign
consistency and significance -- reduces estimate variance, supplementary
to (never replacing) the chronological walk-forward dev/validation
split already reported.
"""
from __future__ import annotations

import sys
from itertools import combinations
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
N_GROUPS = 8


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    marked = build_streak_events(rth)
    events = marked[(marked["streak_dir"] != 0) & (marked["streak_shape"].isin(["accelerating", "decelerating"]))].copy()
    log_close = np.log(marked["close"])
    fwd = log_close.shift(-HORIZON_MIN) - log_close
    sub_fwd = fwd.reindex(events.index).dropna()
    events = events.loc[sub_fwd.index]
    events["fwd_signed"] = sub_fwd * events["streak_dir"]

    n = len(events)
    print(f"Pooled 2020-2025 monotonic-body streak events: n={n:,}")
    group_edges = np.linspace(0, n, N_GROUPS + 1, dtype=int)
    events = events.sort_index()
    group_ids = np.zeros(n, dtype=int)
    for g in range(N_GROUPS):
        group_ids[group_edges[g]:group_edges[g + 1]] = g
    events["group"] = group_ids

    paths = list(combinations(range(N_GROUPS), 2))
    print(f"Testing all C({N_GROUPS},2)={len(paths)} combinatorial 2-group paths...\n")

    correct_sign = 0
    correct_and_sig = 0
    for g1, g2 in paths:
        sub = events[events["group"].isin([g1, g2])]
        signed = sub["fwd_signed"].tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=1000, seed=0)
        is_correct = res.point_estimate < 0  # reversal-consistent
        is_sig = res.p_value < 0.05
        if is_correct:
            correct_sign += 1
        if is_correct and is_sig:
            correct_and_sig += 1

    print(f"Correctly signed (reversal): {correct_sign}/{len(paths)} ({correct_sign/len(paths):.1%})")
    print(f"Correctly signed AND individually significant: {correct_and_sig}/{len(paths)} ({correct_and_sig/len(paths):.1%})")


if __name__ == "__main__":
    main()
