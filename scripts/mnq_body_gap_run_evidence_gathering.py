"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.257+)

Track B (owner-directed 2026-09-10: "Find new mechanisms that could
produce a small, short-horizon directional imbalance on MNQ, gold/USD,
using OHLC" -- an explicit redirect away from macro/cross-asset data
back to genuinely fresh price-STRUCTURE mechanisms). A genuinely novel,
OHLC-native construction never tested in this program: a "BODY-GAP RUN"
-- consecutive 1-minute bars whose own candle BODIES (not wicks) do not
overlap at all, a materially stricter momentum-quality signal than every
prior streak construction (which only required same-direction closes,
v19.2/v22.76/v22.234's own CLV run, or same-direction returns).

A body-gap-up bar: min(open,close) of bar i is STRICTLY ABOVE
max(open,close) of bar i-1 -- every single bar's own real body sits
entirely above the prior bar's own real body, with no give-back
whatsoever between consecutive bars. A body-gap-down run is the mirror.
This is a "staircase" pattern reflecting sustained, completely
uninterrupted directional pressure -- a genuinely different, stricter
condition than the already-tested MNQ_SMBR1 family (which used MONOTONIC
BODY SIZE within a same-direction streak, not body location/overlap, and
is BLOCKED for a confirmed retrospective-lookahead flaw, v22.100).

CRITICAL CAUSALITY DESIGN, learned directly from the SMBR1 lookahead
lesson: this construction fires the FIRST TIME a run reaches exactly
RUN_LENGTH consecutive body-gap bars -- i.e., at the N-th bar's own
close, using only that bar and all PRIOR bars. This never requires
knowing whether the NEXT bar continues or breaks the pattern (SMBR1's
own fatal flaw was firing at the streak's own RETROSPECTIVE final bar,
which is only knowable once the following bar's own direction is seen).
A live trader observing bars arrive one at a time would see this exact
same event at this exact same moment.

Mechanism, named loser (Part II Sec II.6): EXHAUSTION (a run this
uninterrupted reflects a one-sided, urgent order-flow burst that has
consumed the readily-available liquidity on one side -- the next
participants to arrive are disproportionately likely to fade a move that
has already fully priced in the immediate order-flow imbalance) vs.
CONTINUATION (the total absence of any give-back reflects sustained,
still-unfolding informed pressure that continues). Both tested with
equal seriousness -- no direction assumed.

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

RUN_LENGTH = 4  # bars required to fire (a priori choice, tested for robustness later if promising)
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_body_gap_runs(rth: pd.DataFrame) -> pd.Series:
    """Returns a Series of direction (+1/-1/0) marking the exact bar where a
    RUN_LENGTH-bar body-gap run is FIRST completed -- fully causal, uses
    only the current bar and prior bars, no lookahead."""
    body_hi = np.maximum(rth["open"], rth["close"]).to_numpy()
    body_lo = np.minimum(rth["open"], rth["close"]).to_numpy()
    n = len(rth)
    direction = np.zeros(n, dtype=int)

    up_run = 0
    down_run = 0
    for i in range(1, n):
        # body-gap-up: this bar's own body sits entirely above the prior bar's own body
        if body_lo[i] > body_hi[i - 1]:
            up_run += 1
        else:
            up_run = 0
        if body_hi[i] < body_lo[i - 1]:
            down_run += 1
        else:
            down_run = 0

        if up_run == RUN_LENGTH:
            direction[i] = 1
        elif down_run == RUN_LENGTH:
            direction[i] = -1

    return pd.Series(direction, index=rth.index)


def run_block(rth: pd.DataFrame, direction: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block_mask = (rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())
    block_dir = direction[block_mask]
    events = block_dir[block_dir != 0]
    print(f"  n body-gap-run events (length={RUN_LENGTH}): {len(events):,} "
          f"({(events==1).sum():,} up, {(events==-1).sum():,} down)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(rth["close"])
    for hyp_name, direction_multiplier in [("EXHAUSTION (fade)", -1), ("CONTINUATION", +1)]:
        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h) - log_close
            fwd_events = fwd.reindex(events.index)
            signed = (fwd_events * events * direction_multiplier).dropna().tolist()
            if len(signed) < 20:
                continue
            res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    [{hyp_name:>18}] {h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    direction = find_body_gap_runs(rth)

    run_block(rth, direction, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, direction, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print(f"Tests a {RUN_LENGTH}-bar BODY-GAP run (consecutive non-overlapping candle bodies, a")
    print("stricter momentum-quality signal than any prior streak construction) -- fully causal,")
    print("fires at the run's own Nth OBSERVED bar, never requiring future-bar knowledge.")


if __name__ == "__main__":
    main()
