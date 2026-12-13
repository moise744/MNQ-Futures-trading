"""Deliberate year-by-year replication check on the Value-Area-width
magnitude classifier (v22.198+), justified by the closeness of the
pooled result (dev p=0.0027, validation p=0.0540, both same-signed --
narrow VA predicts a NARROWER, not wider, next-day range), mirroring
the established precedent (v19.21, v22.49-50) for checking a candidate
this close before drawing further conclusions.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_value_area_width_volatility_evidence_gathering import build_panel

BLOCK_SIZE = 5
YEARS = list(range(2020, 2026))


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    panel = build_panel(rth)

    print(f"\nYear-by-year replication:")
    print(f"{'Year':<6}{'n':>6}{'diff':>14}{'p':>10}  Lean")
    for year in YEARS:
        block = panel[panel.index.year == year]
        if len(block) < 60:
            print(f"{year:<6}{len(block):>6}  too few days, skipping")
            continue
        threshold_lo = block["va_width_ratio"].quantile(1 / 3)
        threshold_hi = block["va_width_ratio"].quantile(2 / 3)
        narrow = block[block["va_width_ratio"] <= threshold_lo]
        wide = block[block["va_width_ratio"] >= threshold_hi]
        diff = block_bootstrap_difference(narrow["next_rth_range"].tolist(), wide["next_rth_range"].tolist(),
                                           block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if diff.p_value < 0.05 else ""
        lean = "PERSISTENCE (narrow->narrower)" if diff.point_estimate < 0 else "COILED-SPRING (narrow->wider)"
        print(f"{year:<6}{len(block):>6}{diff.point_estimate:>14.2f}{diff.p_value:>10.4f}  {lean} {sig}")


if __name__ == "__main__":
    main()
