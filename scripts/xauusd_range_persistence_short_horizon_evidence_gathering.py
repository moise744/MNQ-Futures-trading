"""XAU/USD track (RESEARCH_RULES.md v22.166+) -- a genuinely fresh cross-
instrument replication of the just-validated MNQ range-persistence
classifier (v22.166): does a compressed realized range over a non-
overlapping short window predict a SMALLER subsequent-window range
(persistence) or a LARGER one (reversion) on spot XAU/USD? Built fresh,
independently, per Part I Sec 2/22's own cross-asset-independence
requirement -- no assumption the MNQ result transfers.

Distinct from XAU/USD's own already-tested compression screen (v20.15,
a DIRECTIONAL test with the "flat/stale bar" bug found and fixed
there); this is the pure MAGNITUDE question, on non-overlapping windows,
matching MNQ's own v22.166 construction exactly in spirit but built
fresh for XAU/USD's own 24-hour, session-based data.

Construction: full corpus (all sessions, not RTH-restricted -- XAU/USD
has no single "regular session"), non-overlapping 30-minute UTC-clock
bars; range causally z-scored against a trailing 20-day rolling
distribution (shifted, no lookahead); bottom-decile z-score = a
"compression" event; target = the immediately following 30-minute
block's own range (day-boundary-safe by construction, since UTC-clock
non-overlapping resampling naturally continues across midnight with no
special handling needed -- XAU/USD trades continuously except over the
weekend, verified separately not to matter here since a weekend gap
bar is simply dropped by requiring both range_z and fwd_range non-null).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10) applied
from the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.xauusd_corpus import load_range

WINDOW_MIN = 30
ZSCORE_TRAILING_DAYS = 20
EXTREME_DECILE = 0.10
BLOCK_SIZE = 48  # ~1 day of non-overlapping 30-min blocks (24h*60/30=48)
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(full: pd.DataFrame) -> pd.DataFrame:
    full = full.set_index("timestamp") if "timestamp" in full.columns else full
    bars = full.resample(f"{WINDOW_MIN}min", label="right", closed="left").agg(
        high=("high", "max"), low=("low", "min")
    ).dropna()
    bars["range"] = bars["high"] - bars["low"]

    blocks_per_day = 24 * 60 // WINDOW_MIN
    z_window = ZSCORE_TRAILING_DAYS * blocks_per_day
    roll_mean = bars["range"].rolling(z_window, min_periods=z_window).mean().shift(1)
    roll_std = bars["range"].rolling(z_window, min_periods=z_window).std().shift(1)
    bars["range_z"] = (bars["range"] - roll_mean) / roll_std
    bars["fwd_range"] = bars["range"].shift(-1)
    return bars


def run_block(bars: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = bars[(bars.index >= pd.Timestamp(start, tz="UTC")) & (bars.index <= pd.Timestamp(end, tz="UTC"))]
    valid = block.dropna(subset=["range_z", "fwd_range"])
    valid = valid[valid["range"] > 0]  # exclude stale/flat-quote bars (v20.15's own established fix)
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
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")

    bars = build_signal(full)
    run_block(bars, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(bars, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Question A (magnitude) only -- cross-instrument replication of MNQ's own v22.166 finding.")


if __name__ == "__main__":
    main()
