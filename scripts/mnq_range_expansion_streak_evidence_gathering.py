"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.265+)

Track B, refocused on genuinely fresh OHLC-native price-structure
mechanisms per owner redirect (2026-09-10). A genuinely novel
construction never tested in this program: a "RANGE-EXPANSION STREAK"
-- N consecutive 1-minute bars each with a strictly LARGER range (high
-low) than the immediately preceding bar, regardless of each bar's own
individual direction -- a "volatility acceleration" pattern, distinct
from every prior streak construction (all of which require same
-direction CLOSES or non-overlapping BODIES, never a monotonic RANGE
-magnitude condition irrespective of direction). Also genuinely distinct
from the already-tested "conviction bar" (a single bar's own size +
close-location, v22.259) and "body-gap run" (body location/overlap
across bars, v22.258) -- this is the first construction to require
MULTIPLE consecutive bars each escalating in raw range specifically.

CAUSAL DESIGN (learned directly from the SMBR1/single-bar-absorption
lessons): fires the first time a run reaches exactly N consecutive
range-escalating bars, at that bar's own close, using only that bar and
prior bars -- never requiring knowledge of whether the escalation
continues or breaks on a future bar.

Mechanism, named loser (Part II Sec II.6): a genuinely escalating range,
bar after bar, reflects urgency building in the order flow -- each
successive bar attracting MORE aggressive participation than the last.
CONTINUATION (the urgency is genuine and still-unfolding, the
directional move implied by the window's own net price change persists)
vs. REVERSAL (an accelerating range is itself a classic capitulation/
climax signature -- the move exhausts precisely because it escalated too
quickly). Direction is defined as the sign of the window's own net price
change (last bar's own close minus first bar's own open), since range
itself carries no directional sign.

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

RUN_LENGTH = 4  # bars required to fire
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_range_expansion_streaks(rth: pd.DataFrame) -> pd.Series:
    """Returns a Series of direction (+1/-1/0) marking the exact bar where a
    RUN_LENGTH-bar range-expansion run is FIRST completed -- fully causal."""
    bar_range = (rth["high"] - rth["low"]).to_numpy()
    opens, closes = rth["open"].to_numpy(), rth["close"].to_numpy()
    n = len(rth)
    direction = np.zeros(n, dtype=int)

    run = 0
    for i in range(1, n):
        if bar_range[i] > bar_range[i - 1]:
            run += 1
        else:
            run = 0

        if run == RUN_LENGTH:
            window_start = i - RUN_LENGTH
            net_change = closes[i] - opens[window_start]
            direction[i] = int(np.sign(net_change))

    return pd.Series(direction, index=rth.index)


def run_block(rth: pd.DataFrame, direction: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block_mask = (rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())
    block_dir = direction[block_mask]
    events = block_dir[block_dir != 0]
    print(f"  n range-expansion-streak events (length={RUN_LENGTH}): {len(events):,} "
          f"({(events==1).sum():,} net-up, {(events==-1).sum():,} net-down)")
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

    direction = find_range_expansion_streaks(rth)

    run_block(rth, direction, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, direction, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print(f"Tests a {RUN_LENGTH}-bar RANGE-EXPANSION streak (monotonically escalating bar range,")
    print("regardless of each bar's own direction) -- fully causal, never tested before.")


if __name__ == "__main__":
    main()
