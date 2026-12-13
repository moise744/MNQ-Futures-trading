"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.198+)
-- a genuinely fresh MAGNITUDE (Question A) question using the already
-built Value Area infrastructure (v22.75, NULL for the directional re
-entry hypothesis): does a NARROW prior-day Value Area (tight consensus
around fair value) predict a WIDER following-day RTH range -- a "coiled
spring" account at the auction-theory level, distinct from every other
compression/expansion magnitude classifier tested so far (which all use
a rolling PRICE-RANGE statistic, not a volume-weighted CONSENSUS-WIDTH
measure).

Mechanism (Question A only -- no directional claim, RESEARCH_RULES.md Sec 6): a
narrow Value Area reflects unusually strong one-day consensus about fair
value (70% of volume concentrated in a tight price band) -- this
compressed consensus is plausibly fragile and prone to a larger
resolution move the following day once new information or participation
arrives, mirroring the same "compression precedes expansion" logic
already validated via pure price-range persistence (v22.166) but applied
to a volume-weighted CONSENSUS measure instead.

Construction: reuses the identical coarse volume-profile Value-Area
computation from v22.75 verbatim (`compute_daily_value_area`). Value
Area width (VAH - VAL) causally normalized by a trailing 20-day average,
terciled; target = the FOLLOWING day's own RTH range (high-low),
similarly normalized for direct comparability.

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
from mnq_value_area_reentry_evidence_gathering import compute_daily_value_area

VA_WIDTH_WINDOW = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    va = compute_daily_value_area(rth)
    va["va_width"] = va["vah"] - va["val"]
    va.index = pd.to_datetime(va.index)
    va = va.sort_index()

    daily_range = rth.groupby("trade_date").apply(lambda g: g["high"].max() - g["low"].min())
    daily_range.index = pd.to_datetime(daily_range.index)
    daily_range = daily_range.sort_index()

    panel = pd.DataFrame({"va_width": va["va_width"]}).join(pd.DataFrame({"rth_range": daily_range}), how="inner")
    panel["va_width_avg20"] = panel["va_width"].shift(1).rolling(VA_WIDTH_WINDOW).mean()
    panel["va_width_ratio"] = panel["va_width"] / panel["va_width_avg20"]
    panel["next_rth_range"] = panel["rth_range"].shift(-1)
    return panel.dropna()


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    threshold_lo = block["va_width_ratio"].quantile(1 / 3)
    threshold_hi = block["va_width_ratio"].quantile(2 / 3)
    narrow = block[block["va_width_ratio"] <= threshold_lo]
    wide = block[block["va_width_ratio"] >= threshold_hi]
    print(f"  n days: {len(block):,}, narrow-VA n={len(narrow):,}, wide-VA n={len(wide):,}")
    print(f"  narrow-VA mean next-day RTH range: {narrow['next_rth_range'].mean():.2f} pts")
    print(f"  wide-VA mean next-day RTH range: {wide['next_rth_range'].mean():.2f} pts")

    diff = block_bootstrap_difference(narrow["next_rth_range"].tolist(), wide["next_rth_range"].tolist(),
                                       block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if diff.p_value < 0.05 else "not significant"
    lean = "NARROW VA -> WIDER next-day range (coiled spring)" if diff.point_estimate > 0 else "NARROW VA -> NARROWER next-day range"
    print(f"  diff (narrow - wide): {diff.point_estimate:+.2f} pts, p={diff.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Computing daily Value Area width + next-day RTH range panel...")
    panel = build_panel(rth)
    print(f"Total usable trading days (2020-2025): {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (Question A/magnitude only, not a formal hypothesis)")
    print("=" * 78)
    print("A volume-weighted CONSENSUS-WIDTH compression classifier, genuinely distinct from every prior")
    print("pure-price-range compression measure. Question A only -- no directional claim.")


if __name__ == "__main__":
    main()
