"""XAU/USD track (RESEARCH_RULES.md v22.185+) -- cross-instrument test of the
overnight-range magnitude classifier just validated on MNQ (v22.185):
does an elevated pre-New-York-session price range (Tokyo + London
sessions combined, the direct XAU/USD analogue of MNQ's own overnight/
Globex-to-RTH structure) predict a larger realized-volatility NEW YORK
session? Built and parameterized independently, no assumption the MNQ
result transfers (Part I Sec 2/22).

Distinct from the already-tested Asian-range/London-volatility screen
(v22.73, NULL) in two ways: (1) the "overnight" predictor here combines
BOTH Tokyo and London sessions (the full pre-NY window, mirroring MNQ's
own full Globex-to-RTH-open structure), not Tokyo alone; (2) the target
is NY-session realized volatility specifically, not London's own range/
volatility as in v22.73.

Mechanism (Question A only -- no directional claim, RESEARCH_RULES.md Sec 6):
identical "coiled spring" account already used for MNQ's own overnight
-range/volume screens -- an elevated pre-NY range reflects a genuine,
still-unresolved price-discovery event that continues playing out once
NY's own deeper liquidity pool opens.

Construction: `session_label` (already-established infrastructure)
identifies Tokyo/London/NY bars per UTC calendar date (already verified,
v22.67, that Tokyo and London sessions fall on the same UTC date); pre
-NY range = max-high minus min-low across all Tokyo+London-labeled bars
that date; NY realized volatility = std of 1-min log returns among that
date's own NY-labeled bars; pre-NY range causally normalized by a
trailing 20-day average, terciled.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.features.xauusd_sessions import session_label
from engine.xauusd_corpus import load_range

ADR_WINDOW = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(full: pd.DataFrame) -> pd.DataFrame:
    full = full.copy()
    full["session"] = session_label(full["timestamp"])
    full["utc_date"] = full["timestamp"].dt.date

    pre_ny = full[full["session"].isin(["tokyo", "london"])]
    pre_ny_range = pre_ny.groupby("utc_date").apply(lambda g: g["high"].max() - g["low"].min())

    ny = full[full["session"] == "new_york"].copy()
    ny["log_ret"] = np.log(ny["close"]).diff()
    ny_rv = ny.groupby("utc_date")["log_ret"].std()

    panel = pd.DataFrame({"pre_ny_range": pre_ny_range}).join(pd.DataFrame({"ny_rv": ny_rv}), how="inner")
    panel.index = pd.to_datetime(panel.index)
    return panel.sort_index()


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))].dropna()
    threshold_lo = block["range_ratio"].quantile(1 / 3)
    threshold_hi = block["range_ratio"].quantile(2 / 3)
    low = block[block["range_ratio"] <= threshold_lo]
    high = block[block["range_ratio"] >= threshold_hi]
    print(f"  n days: {len(block):,}, low-tercile n={len(low):,}, high-tercile n={len(high):,}")
    print(f"  low-tercile mean NY realized vol: {low['ny_rv'].mean():.6f}")
    print(f"  high-tercile mean NY realized vol: {high['ny_rv'].mean():.6f}")

    diff = block_bootstrap_difference(high["ny_rv"].tolist(), low["ny_rv"].tolist(),
                                       block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if diff.p_value < 0.05 else "not significant"
    lean = "HIGH pre-NY range -> LARGER NY vol (coiled spring)" if diff.point_estimate > 0 else "HIGH pre-NY range -> SMALLER NY vol"
    print(f"  diff (high - low): {diff.point_estimate:+.6f}, p={diff.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")

    panel = build_daily_panel(full)
    panel["range_avg20"] = panel["pre_ny_range"].shift(1).rolling(ADR_WINDOW).mean()
    panel["range_ratio"] = panel["pre_ny_range"] / panel["range_avg20"]

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (Question A/magnitude only, not a formal hypothesis)")
    print("=" * 78)
    print("Cross-instrument test of MNQ's own v22.185 finding, built fresh, not assumed to transfer.")


if __name__ == "__main__":
    main()
