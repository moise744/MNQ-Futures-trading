"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.165+)
-- resuming the fourth-independent-edge search: a genuinely fresh
Question A (magnitude, not direction -- Part I Sec 6) construction never
tested in exactly this form on MNQ: does a compressed REALIZED RANGE
over a non-overlapping short intraday window predict a SMALLER
subsequent-window range (short-horizon volatility PERSISTENCE/
clustering, the standard GARCH-type finding) or a LARGER one (naive
mean-reversion, "coiled spring")?

Distinct from every already-tested volatility construction on this
program: the activity-clustering-ratio classifier (v22.1/v22.148) uses
the Fano factor (Var/Mean) of trailing VOLUME, not realized range
directly; VPIN (v22.160) uses a volume-clock, BVC-based order-flow
toxicity measure; the original Phase A range-compression screen (v19.4)
tested compression predicting a DIRECTIONAL break, not magnitude. This
screen asks the plain, direct question -- does a quiet window predict
another quiet window, or a violent one -- using raw realized range on
NON-OVERLAPPING windows specifically to avoid inflating significance
via the massive autocorrelation a minute-by-minute rolling-window
evaluation would create (Part I Sec 14/Part II Sec II.5's own
"bets, not bars" discipline, applied directly to a magnitude-only
construction for the first time on this program).

Mechanism, named loser (Part II Sec II.6): NONE required for a pure
magnitude claim (Part I Sec 6) -- this is a volatility-clustering fact
about liquidity provision (market makers/liquidity providers widen or
narrow quotes in a serially-correlated way as realized activity itself
persists over short horizons), not a directional edge.

Construction: RTH-only, OHLC (no volume needed). Non-overlapping
30-minute bars (high-low range of each block); range causally z-scored
against a trailing 20-day rolling distribution of the same series
(shifted by one block, no lookahead). Bottom-decile z-score = a
"compression" event. Target = the immediately FOLLOWING non-overlapping
30-minute block's own range, compared between compression events and
all other blocks via a block-bootstrap difference-of-means test.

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
from engine.features.significance import block_bootstrap_difference
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

WINDOW_MIN = 30
ZSCORE_TRAILING_DAYS = 20
EXTREME_DECILE = 0.10
BLOCK_SIZE = 13  # ~1 RTH day of non-overlapping 30-min blocks (390min/30min = 13)
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    # Non-overlapping blocks WITHIN each RTH day only -- resampling naively across day
    # boundaries would create a spurious "block" spanning the overnight gap; grouping by
    # trade_date first and resampling within each day avoids that.
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    blocks = []
    for date, day_df in rth.groupby("trade_date"):
        b = day_df.resample(f"{WINDOW_MIN}min", label="right", closed="left").agg(
            high=("high", "max"), low=("low", "min")
        ).dropna()
        b["trade_date"] = date
        blocks.append(b)
    bars = pd.concat(blocks).sort_index()
    bars["range"] = bars["high"] - bars["low"]

    blocks_per_day = 390 // WINDOW_MIN
    z_window = ZSCORE_TRAILING_DAYS * blocks_per_day
    roll_mean = bars["range"].rolling(z_window, min_periods=z_window).mean().shift(1)
    roll_std = bars["range"].rolling(z_window, min_periods=z_window).std().shift(1)
    bars["range_z"] = (bars["range"] - roll_mean) / roll_std

    # fwd_range must be the NEXT block WITHIN THE SAME TRADING DAY -- the last block of a day
    # has no valid same-day successor (the overnight gap intervenes), so it must be NaN, not
    # silently pick up tomorrow's own first block via a naive .shift(-1) on the concatenated series.
    bars["fwd_range_raw"] = bars["range"].shift(-1)
    bars["fwd_trade_date"] = bars["trade_date"].shift(-1)
    bars["fwd_range"] = bars["fwd_range_raw"].where(bars["fwd_trade_date"] == bars["trade_date"])
    return bars


def run_block(bars: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = bars[(bars.index >= pd.Timestamp(start, tz="America/New_York")) &
                 (bars.index <= pd.Timestamp(end, tz="America/New_York"))]
    valid = block.dropna(subset=["range_z", "fwd_range"])
    threshold = valid["range_z"].quantile(EXTREME_DECILE)

    compressed = valid.loc[valid["range_z"] <= threshold, "fwd_range"]
    others = valid.loc[valid["range_z"] > threshold, "fwd_range"]
    print(f"  n compression events: {len(compressed):,}, n other blocks: {len(others):,}")
    print(f"  mean fwd_range | compression = {compressed.mean():.4f}, mean fwd_range | other = {others.mean():.4f}")

    res = block_bootstrap_difference(compressed.tolist(), others.tolist(), block_size_a=BLOCK_SIZE,
                                      block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "PERSISTENCE (compression -> smaller forward range)" if res.point_estimate < 0 else \
           "REVERSION (compression -> larger forward range)"
    print(f"  difference (compression - other): {res.point_estimate:+.4f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    bars = build_signal(rth)

    run_block(bars, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(bars, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Question A (magnitude) only -- makes no directional claim (Part I Sec 6).")


if __name__ == "__main__":
    main()
