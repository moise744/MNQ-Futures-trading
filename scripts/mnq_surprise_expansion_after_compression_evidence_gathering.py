"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.167+)
-- continuing the fourth-independent-DIRECTIONAL-edge search: a fresh,
sequence-based construction building on the just-validated range-
persistence finding (v22.166), but asking a genuinely different,
directional question -- not a regime-conditioning test of an existing
candidate (the family of attempt already tried repeatedly on this
program, e.g. v22.2/22.19/22.21/22.74, all NULL/contradicted).

MARKET STATE: a compressed 30-minute block (bottom-decile causal range
z-score, identical to v22.166's own definition).
EVENT: persistence FAILS -- the immediately following 30-minute block's
own range is anomalously large (top-tercile of the range distribution
among all blocks that followed a compression event), i.e. a "surprise
expansion" breaking the otherwise-dominant persistence pattern.
MICROSTRUCTURE REACTION / QUESTION: does the DIRECTION of that surprise
-expansion block (its own signed close-to-open move) predict CONTINUATION
or REVERSAL in the block immediately following it (the third block in
the sequence)?

Mechanism, named loser (Part II Sec II.6): a surprise expansion after a
quiet, low-participation period plausibly reflects a genuine, newly-
arrived information shock (favoring CONTINUATION -- participants who
fade an informed break too early are disadvantaged) OR an overreaction
by thin, still-repricing liquidity that just emerged from a quiet
regime with wide, stale quotes (favoring REVERSAL -- participants who
chase the "surprise" as if fully informed are disadvantaged). Both
tested with equal seriousness -- no assumption in advance.

Construction: reuses the identical compression-event definition and
non-overlapping 30-minute RTH-day-bounded blocks from v22.166 verbatim.
Among compression events, the following block is classified as a
"surprise expansion" if its own range is in the top tercile of the
compression-population's own fwd_range distribution (computed causally
within each evaluation block separately, no lookahead into validation).
Direction = sign of that surprise-expansion block's own (close-open).
Target = the THIRD block's own forward return (close-to-close from the
surprise-expansion block's own close to the following block's own
close), signed onto the surprise-expansion's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10) applied from the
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
from mnq_range_persistence_short_horizon_evidence_gathering import (
    EXTREME_DECILE, WINDOW_MIN, build_signal,
)

BLOCK_SIZE = 13
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal_with_ohlc(rth: pd.DataFrame) -> pd.DataFrame:
    """v22.166's own build_signal (frozen, unmodified, imported above) only
    aggregates high/low. This adds open/close via the identical per-day,
    non-overlapping resampling, then merges them in -- needed here to
    compute the surprise-expansion block's own direction and the third
    block's own close-to-close return, which v22.166's own screen never
    required."""
    bars = build_signal(rth)
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    oc_blocks = []
    for date, day_df in rth.groupby("trade_date"):
        b = day_df.resample(f"{WINDOW_MIN}min", label="right", closed="left").agg(
            open=("open", "first"), close=("close", "last")
        ).dropna()
        oc_blocks.append(b)
    oc = pd.concat(oc_blocks).sort_index()
    bars["open"] = oc["open"]
    bars["close"] = oc["close"]
    return bars


def run_block(bars: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = bars[(bars.index >= pd.Timestamp(start, tz="America/New_York")) &
                 (bars.index <= pd.Timestamp(end, tz="America/New_York"))].copy()
    valid = block.dropna(subset=["range_z", "fwd_range"])
    threshold = valid["range_z"].quantile(EXTREME_DECILE)
    compression_events = valid[valid["range_z"] <= threshold]
    print(f"  n compression events: {len(compression_events):,}")

    # "Surprise expansion" = the compression event's own following block (fwd_range) is in the
    # TOP TERCILE of the compression population's own fwd_range distribution.
    surprise_threshold = compression_events["fwd_range"].quantile(2 / 3)
    surprises = compression_events[compression_events["fwd_range"] >= surprise_threshold]
    print(f"  n surprise-expansion events: {len(surprises):,}")
    if len(surprises) < 20:
        print("  too few events, skipping")
        return

    # The surprise-expansion block's OWN index is the compression event's own timestamp + 1
    # window (i.e., the NEXT bar in the concatenated, sorted `bars` index). Find it directly.
    idx_list = list(bars.index)
    idx_pos = {ts: i for i, ts in enumerate(idx_list)}
    open_s, close_s = bars["open"], bars["close"]

    directions, targets = [], []
    for ts in surprises.index:
        pos = idx_pos.get(ts)
        if pos is None or pos + 2 >= len(idx_list):
            continue
        expansion_ts = idx_list[pos + 1]
        third_ts = idx_list[pos + 2]
        # Same-day guard: the expansion block and the third block must be genuinely
        # sequential same-day blocks, not spanning an overnight gap.
        if bars.loc[expansion_ts, "trade_date"] != bars.loc[ts, "trade_date"]:
            continue
        if bars.loc[third_ts, "trade_date"] != bars.loc[expansion_ts, "trade_date"]:
            continue
        expansion_dir = np.sign(close_s.loc[expansion_ts] - open_s.loc[expansion_ts])
        if expansion_dir == 0:
            continue
        third_ret = np.log(close_s.loc[third_ts]) - np.log(close_s.loc[expansion_ts])
        directions.append(expansion_dir)
        targets.append(third_ret * expansion_dir)

    n = len(targets)
    print(f"  n usable sequences: {n}")
    if n < 20:
        print("  too few usable sequences, skipping")
        return
    res = block_bootstrap_mean(targets, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
    print(f"  third-block return (signed onto expansion's own direction): mean={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    bars = build_signal_with_ohlc(rth)

    run_block(bars, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(bars, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Continuation and reversal tested with equal seriousness (Part I Sec 71).")


if __name__ == "__main__":
    main()
