"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.75+) --
a genuinely fresh refinement of the already-tested consecutive-same-
direction-bars streak screen (Phase A screen 2, v19.2, MARGINAL): rather
than streak LENGTH alone, this classifies each streak by the SHAPE of
its own candle bodies -- ACCELERATING (each bar's own body size >= the
previous bar's) vs DECELERATING (monotonically shrinking bodies) -- a
genuinely distinct dimension never tested on this candidate before.

Not a rescue of v19.2's own already-closed pooled result (Part I Sec 12):
body-shape is an independently-motivated new dimension, applied to a
comparable (not identical) streak population.

Mechanism, named loser (Part II Sec II.6): an ACCELERATING streak
(each successive bar's own range/body expanding) reflects genuinely
strengthening, still-building momentum -- late entrants joining a real
move, favoring CONTINUATION, with early counter-trend fade attempts the
losing side. A DECELERATING streak (shrinking bodies despite the same
net direction) reflects waning conviction/exhaustion as the move runs
out of genuinely new participation -- favoring REVERSAL, with late
trend-followers chasing an already-exhausted move the losing side. Both
tested with equal seriousness.

Construction: RTH-only, pure OHLC. A streak = 3+ consecutive same-
direction 1-minute closes (matching v19.2's own minimum length);
ACCELERATING = every bar's own |close-open| >= the immediately preceding
bar's own |close-open| within the streak; DECELERATING = every bar's own
|close-open| <= the immediately preceding bar's own (strict monotonic
shrink, at least one strict decrease); streaks matching neither pattern
(mixed) are excluded. Forward return signed onto streak direction,
tested for each subtype.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
1/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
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

MIN_STREAK = 3
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_streak_events(df: pd.DataFrame) -> pd.DataFrame:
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
        if length >= MIN_STREAK:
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


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = df[(df.index >= pd.Timestamp(start, tz=df.index.tz)) & (df.index <= pd.Timestamp(end, tz=df.index.tz))]
    marked = build_streak_events(block)
    log_close = np.log(marked["close"])

    for shape in ["accelerating", "decelerating"]:
        events = marked[(marked["streak_dir"] != 0) & (marked["streak_shape"] == shape)]
        print(f"  -- {shape.upper()} streaks (n={len(events):,}) --")
        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h) - log_close
            sub_fwd = fwd.reindex(events.index).dropna()
            e = events.loc[sub_fwd.index]
            signed = sub_fwd * e["streak_dir"]
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Classifies same-direction streaks (v19.2's own family) by candle-body SHAPE (accelerating vs")
    print("decelerating) -- a genuinely new dimension, not previously tested on this candidate.")


if __name__ == "__main__":
    main()
