"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.263+)

Track B, refocused on genuinely fresh OHLC-native price-structure
mechanisms per owner redirect (2026-09-10). A genuinely novel candle
-sequence construction never tested in this program: a "CHOP BREAK" --
the first bar that ends a run of ALTERNATING-direction bars (up-down-up
-down..., a classic indecision/chop market state, explicitly named in
RESEARCH_RULES.md's own price-behavior family list but never itself isolated as
a construction) by closing in the SAME direction as the immediately
preceding bar. Genuinely distinct from every already-tested streak
construction (all of which test the CONTINUATION of a same-direction
run, never the END of an ALTERNATING one).

CAUSAL DESIGN (learned directly from the SMBR1/single-bar-absorption
lessons): fires at the exact bar that breaks the chop -- using only that
bar and all prior bars, no forward-looking confirmation required. A live
trader observing bars arrive one at a time would see this exact event at
this exact moment.

Mechanism, named loser (Part II Sec II.6): CONTINUATION (a chop/
alternating state reflects a genuine standoff between buyers and
sellers; the first bar to break that standoff by confirming the SAME
direction as the immediately preceding bar reflects one side finally
gaining the upper hand, plausibly the start of a new directional move)
vs. REVERSAL/RESUMED-CHOP (the market simply reverts to alternating,
since the "break" reflects noise rather than a genuine resolution). Both
tested with equal seriousness.

Construction: RTH-only, pure OHLC. A chop run of length K (K=4 bars, an
a priori choice) requires K consecutive bars whose own directions
strictly alternate (up,down,up,down or down,up,down,up); the break event
is the very next bar after such a run, whose own direction MATCHES the
run's own final bar (i.e., the alternation fails); forward return
signed onto the break bar's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not
a pre-registered hypothesis, no variant budget consumed. Split-sample
discipline applied from the first run: dev 2020-2022, validation 2023
-2025.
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

CHOP_LENGTH = 4  # bars required to alternate before a "break" can be defined
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_chop_breaks(rth: pd.DataFrame) -> pd.Series:
    """Returns a Series of direction (+1/-1/0) marking the exact bar that breaks a
    CHOP_LENGTH-bar alternating run -- fully causal, no lookahead."""
    bar_dir = np.sign(rth["close"] - rth["open"]).to_numpy()
    n = len(rth)
    direction = np.zeros(n, dtype=int)

    for i in range(CHOP_LENGTH, n):
        window = bar_dir[i - CHOP_LENGTH:i]  # the CHOP_LENGTH bars immediately before bar i
        if 0 in window:
            continue  # a flat (open==close) bar breaks the alternation test entirely
        # check strict alternation across the window
        alternates = all(window[j] != window[j + 1] for j in range(len(window) - 1))
        if not alternates:
            continue
        # bar i "breaks" the chop if its own direction matches the window's own final bar
        if bar_dir[i] != 0 and bar_dir[i] == window[-1]:
            direction[i] = int(bar_dir[i])

    return pd.Series(direction, index=rth.index)


def run_block(rth: pd.DataFrame, direction: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block_mask = (rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())
    block_dir = direction[block_mask]
    events = block_dir[block_dir != 0]
    print(f"  n chop-break events (chop length={CHOP_LENGTH}): {len(events):,} "
          f"({(events==1).sum():,} up, {(events==-1).sum():,} down)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(rth["close"])
    for hyp_name, direction_multiplier in [("CONTINUATION", +1), ("REVERSAL", -1)]:
        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h) - log_close
            fwd_events = fwd.reindex(events.index)
            signed = (fwd_events * events * direction_multiplier).dropna().tolist()
            if len(signed) < 20:
                continue
            res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    [{hyp_name:>12}] {h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    direction = find_chop_breaks(rth)

    run_block(rth, direction, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, direction, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print(f"Tests the first bar to break a {CHOP_LENGTH}-bar ALTERNATING (chop) run -- fully causal,")
    print("never tested before, genuinely distinct from every same-direction streak construction.")


if __name__ == "__main__":
    main()
