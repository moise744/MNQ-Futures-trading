"""Parameter-robustness / threshold-artifact-risk check (Part I Sec 11,
Part II Sec II.7) for the monotonic-body streak-reversal candidate
(RESEARCH_RULES.md v22.76). Does the finding depend on the exact MIN_STREAK=3
choice, or hold under reasonable perturbation (streak lengths 4 and 5)?
Reuses the identical build_streak_events logic, parameterized by
min_streak.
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

HORIZON_MIN = 15
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
MIN_STREAK_GRID = [3, 4, 5]


def build_streak_events(df: pd.DataFrame, min_streak: int) -> pd.DataFrame:
    df = df.copy()
    df["log_close"] = np.log(df["close"])
    close_dir = np.sign(df["close"] - df["open"]).to_numpy()
    body = (df["close"] - df["open"]).abs().to_numpy()
    n = len(df)

    streak_dir = np.zeros(n, dtype=int)
    shape = np.array([""] * n, dtype=object)

    i = 0
    while i < n:
        if close_dir[i] == 0:
            i += 1
            continue
        j = i
        while j + 1 < n and close_dir[j + 1] == close_dir[i]:
            j += 1
        length = j - i + 1
        if length >= min_streak:
            bodies = body[i:j + 1]
            is_accel = all(bodies[k] >= bodies[k - 1] for k in range(1, length)) and any(bodies[k] > bodies[k - 1] for k in range(1, length))
            is_decel = all(bodies[k] <= bodies[k - 1] for k in range(1, length)) and any(bodies[k] < bodies[k - 1] for k in range(1, length))
            end_idx = j
            streak_dir[end_idx] = int(close_dir[i])
            if is_accel and not is_decel:
                shape[end_idx] = "accelerating"
            elif is_decel and not is_accel:
                shape[end_idx] = "decelerating"
            else:
                shape[end_idx] = "mixed"
        i = j + 1

    df["streak_dir"] = streak_dir
    df["streak_shape"] = shape
    return df


def run_block(rth: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth[(rth.index >= pd.Timestamp(start, tz=rth.index.tz)) & (rth.index <= pd.Timestamp(end, tz=rth.index.tz))]
    log_close = np.log(block["close"])
    fwd = log_close.shift(-HORIZON_MIN) - log_close

    for min_streak in MIN_STREAK_GRID:
        marked = build_streak_events(block, min_streak)
        events = marked[(marked["streak_dir"] != 0) & (marked["streak_shape"].isin(["accelerating", "decelerating"]))]
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = (sub_fwd * e["streak_dir"]).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else "n.s."
        lean = "REVERSAL" if res.point_estimate < 0 else "CONTINUATION"
        print(f"  min_streak={min_streak}: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nThreshold-artifact-risk check (Part I Sec 11 / Part II Sec II.7)")
    print("=" * 78)
    print("Tests whether the finding depends on the exact MIN_STREAK=3 choice, or holds under reasonable")
    print("perturbation (streak lengths 4, 5).")


if __name__ == "__main__":
    main()
