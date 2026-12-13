"""Year-by-year replication check on the pre-NY-range -> NY-volatility
classifier (v22.185+ cross-instrument test), mirroring the diligence
already applied to the MNQ overnight-range version.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.xauusd_corpus import load_range
from xauusd_pre_ny_range_volatility_evidence_gathering import ADR_WINDOW, build_daily_panel

BLOCK_SIZE = 5
YEARS = list(range(2020, 2026))


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    panel = build_daily_panel(full)
    panel["range_avg20"] = panel["pre_ny_range"].shift(1).rolling(ADR_WINDOW).mean()
    panel["range_ratio"] = panel["pre_ny_range"] / panel["range_avg20"]
    panel = panel.dropna()

    print(f"\nYear-by-year replication:")
    print(f"{'Year':<6}{'n':>6}{'diff':>14}{'p':>10}  Lean")
    for year in YEARS:
        block = panel[panel.index.year == year]
        if len(block) < 60:
            print(f"{year:<6}{len(block):>6}  too few days, skipping")
            continue
        threshold_lo = block["range_ratio"].quantile(1 / 3)
        threshold_hi = block["range_ratio"].quantile(2 / 3)
        low = block[block["range_ratio"] <= threshold_lo]
        high = block[block["range_ratio"] >= threshold_hi]
        diff = block_bootstrap_difference(high["ny_rv"].tolist(), low["ny_rv"].tolist(),
                                           block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if diff.p_value < 0.05 else ""
        lean = "CONFIRMS" if diff.point_estimate > 0 else "CONTRADICTS"
        print(f"{year:<6}{len(block):>6}{diff.point_estimate:>14.6f}{diff.p_value:>10.4f}  {lean} {sig}")


if __name__ == "__main__":
    main()
