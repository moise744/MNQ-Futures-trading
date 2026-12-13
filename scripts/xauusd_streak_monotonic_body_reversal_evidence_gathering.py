"""XAU/USD track (RESEARCH_RULES.md v22.77+) -- a cross-instrument replication
test of MNQ's own newly-found monotonic-body streak-reversal candidate
(MNQ_STREAK_MONOTONIC_BODY_REVERSAL, v22.76-77, PROMISING/EXPLORATORY):
does the same construction -- 3+-bar same-direction streaks with a
monotonic (accelerating OR decelerating) candle-body progression --
show a comparable reversal effect on XAU/USD?

Explicitly NOT an assumption the MNQ result transfers (Part I Sec 2/22's
own cross-asset-independence requirement) -- built and tested fresh on
XAU/USD's own data, with its own independently-reasonable parameter
choices (NY-session-only, matching this track's own established
convention for return-based intraday constructions, e.g. the
continuation-after-absorption screen, v22.38). Either outcome is
informative: a generalizing result would suggest a genuine, cross-
market microstructure phenomenon (exhaustion/momentum-fade after a
monotonically-shaped directional push); a non-generalizing result would
narrow the MNQ finding's own scope, exactly as the overnight-level/
round-number replication tests did for MNQ_CAA1 (v22.23-24) and the
London/NY generalization test did for the XAU/USD Judas-swing candidate
(v22.70).

Mechanism, named loser (Part II Sec II.6): identical to the MNQ version
-- a monotonic body-size progression (whether expanding or shrinking)
reflects a directional push that has run its own natural course,
favoring reversal as late entrants on the losing side of an exhausted
move.

Construction: NY-session-only, pure OHLC. Identical streak/shape logic
to the MNQ script, reused verbatim in spirit (reimplemented for XAU/USD's
own NY-session-filtered bar series). Forward return signed onto streak
direction, pooled across accelerating+decelerating (matching the MNQ
screen's own pooled follow-up population).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 0/60 used). Split-sample discipline (Part I Sec 10) applied
from the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

MIN_STREAK = 3
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_streak_events(df: pd.DataFrame, min_streak: int = MIN_STREAK) -> pd.DataFrame:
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


def run_block(ny: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = ny[(ny.index >= pd.Timestamp(start, tz=ny.index.tz)) & (ny.index <= pd.Timestamp(end, tz=ny.index.tz))]
    marked = build_streak_events(block)
    events = marked[(marked["streak_dir"] != 0) & (marked["streak_shape"].isin(["accelerating", "decelerating"]))]
    print(f"  n monotonic-body streak events: {len(events):,}")

    log_close = np.log(marked["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["streak_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Cross-instrument replication test of MNQ_STREAK_MONOTONIC_BODY_REVERSAL (v22.76) on XAU/USD's")
    print("own NY-session data. Either outcome informative -- not assumed to transfer.")


if __name__ == "__main__":
    main()
