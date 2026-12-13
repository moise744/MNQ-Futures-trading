"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.117+) --
a GENUINELY NEW hypothesis, explicitly NOT a continuation or "fix" of
`MNQ_SMBR1` (per the owner's own standing instruction: any causally-
executable variant of that idea requires fresh Discovery-phase
validation from scratch, never a retroactive patch). `MNQ_SMBR1`'s own
registered construction was found NOT causally executable (RESEARCH_RULES.md
v22.100) because it defined an event at a streak's own RETROSPECTIVE
final bar -- knowable only by seeing the NEXT bar fail to continue the
streak. This screen asks a related but structurally different, fully
causal question from first principles: does an ALREADY-IN-PROGRESS
streak, whose own body-size shape is monotonic SO FAR (using only bars
already observed), predict a fade -- without ever looking past the
current bar.

CAUSALITY, verified by construction, and this is the central design
change from MNQ_SMBR1's own flawed version: the event fires at the
FIRST bar where (a) a same-direction streak of length >= 3 exists
ending at that bar, AND (b) every bar's own body size within that
streak-so-far is monotonically non-decreasing (accelerating-so-far) or
non-increasing (decelerating-so-far) up to and including the current
bar. Nothing about whether the streak continues, extends, or breaks
AFTER this bar is used -- a live trader observing bars one at a time
would identify this exact same event at this exact same moment.

Mechanism, named loser (Part II Sec II.6): identical rationale to the
already-tested (but non-causal) MNQ_SMBR1 -- a streak whose own bodies
are still visibly expanding reflects a still-building, real-time
momentum surge that a fade would be fighting (favoring CONTINUATION,
countertrend fade the losing side); a streak whose own bodies are
already visibly shrinking, even while still same-directional, reflects
waning conviction a fade can exploit (favoring REVERSAL, late chasers
the losing side). Both shapes tested with equal seriousness, exactly as
the original screen did.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
2/60 used). Split-sample discipline (Part I Sec 10) applied from the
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


def build_causal_inprogress_events(df: pd.DataFrame) -> pd.DataFrame:
    """Fully causal by construction: at bar k, only bars <= k are ever inspected. Fires exactly
    once per qualifying streak, at the EARLIEST bar where a length>=3 same-direction streak with
    a monotonic (so-far) body-size shape can already be identified -- never re-evaluated using
    information from bar k+1 or later."""
    df = df.copy()
    close_dir = np.sign(df["close"] - df["open"]).to_numpy()
    body = (df["close"] - df["open"]).abs().to_numpy()
    n = len(df)

    event_dir = np.zeros(n, dtype=int)
    event_shape = np.array([""] * n, dtype=object)

    streak_start = 0
    for k in range(1, n):
        if close_dir[k] == 0 or close_dir[k] != close_dir[k - 1]:
            streak_start = k
            continue
        length = k - streak_start + 1
        if length < MIN_STREAK:
            continue
        # Already fired for this streak at an earlier bar -- don't re-fire (keeps events
        # non-overlapping in the vast majority of cases, since shape rarely flips mid-streak
        # after already being monotonic for 3+ bars).
        if event_dir[streak_start:k].any():
            continue
        bodies = body[streak_start:k + 1]
        is_accel = all(bodies[i] >= bodies[i - 1] for i in range(1, length)) and any(bodies[i] > bodies[i - 1] for i in range(1, length))
        is_decel = all(bodies[i] <= bodies[i - 1] for i in range(1, length)) and any(bodies[i] < bodies[i - 1] for i in range(1, length))
        if is_accel and not is_decel:
            event_dir[k] = int(close_dir[k])
            event_shape[k] = "accelerating"
        elif is_decel and not is_accel:
            event_dir[k] = int(close_dir[k])
            event_shape[k] = "decelerating"

    df["event_dir"] = event_dir
    df["event_shape"] = event_shape
    return df


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = rth_full[(rth_full.index >= pd.Timestamp(start, tz=rth_full.index.tz)) &
                      (rth_full.index <= pd.Timestamp(end, tz=rth_full.index.tz))]
    marked = build_causal_inprogress_events(block)
    events = marked[marked["event_dir"] != 0]
    print(f"  n events: {len(events):,} (accelerating: {(events['event_shape']=='accelerating').sum():,}, "
          f"decelerating: {(events['event_shape']=='decelerating').sum():,})")

    log_close = np.log(marked["close"])
    for shape in ["accelerating", "decelerating"]:
        sub = events[events["event_shape"] == shape]
        print(f"\n  --- {shape} (fade direction) ---")
        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h) - log_close
            sub_fwd = fwd.reindex(sub.index).dropna()
            e = sub.loc[sub_fwd.index]
            fade_signed = -sub_fwd * e["event_dir"]  # fade = bet AGAINST the streak's own direction
            res = block_bootstrap_mean(fade_signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(fade_signed):,}, fade_mean={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("A genuinely NEW, fully causal hypothesis (fires at the EARLIEST in-progress-streak bar,")
    print("never using future bars) -- NOT a continuation or fix of the shelved MNQ_SMBR1.")


if __name__ == "__main__":
    main()
