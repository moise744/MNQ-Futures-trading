"""Year-by-year replication check on the GVZ-level -> XAU/USD forward
realized-volatility magnitude finding (v22.248-candidate, two-gate pass).
Matches the established diligence pattern for any two-gate magnitude
classifier in this program (v22.1, v22.185, v22.186).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.xauusd_corpus import load_range
from xauusd_gvz_level_volatility_evidence_gathering import build_daily_panel, load_gvz_level

BLOCK_SIZE = 5


def main():
    print("Loading XAU/USD Dukascopy corpus and GVZ series...")
    full = load_range("2020-01-01", "2025-12-31")
    panel = build_daily_panel(full)
    gvz_level = load_gvz_level()
    panel = panel.join(gvz_level.rename("gvz_level"), how="inner")

    print(f"\n{'=' * 90}\nYear-by-year replication\n{'=' * 90}")
    for year in range(2020, 2026):
        block = panel[panel.index.year == year].dropna()
        if len(block) < 30:
            print(f"  {year}: too few days ({len(block)}), skipping")
            continue
        lo = block["gvz_level"].quantile(1 / 3)
        hi = block["gvz_level"].quantile(2 / 3)
        low = block[block["gvz_level"] <= lo]
        high = block[block["gvz_level"] >= hi]
        diff = block_bootstrap_difference(high["ny_rv"].tolist(), low["ny_rv"].tolist(),
                                           block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if diff.p_value < 0.05 else "n.s."
        print(f"  {year}: n={len(block):>3} (low={len(low)}, high={len(high)}) "
              f"diff={diff.point_estimate:+.6f} p={diff.p_value:.4f} [{sig}]")


if __name__ == "__main__":
    main()
