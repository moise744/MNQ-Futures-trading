"""MNQ Phase 10 -- year-by-year robustness breakdown on Hypothesis
WWWWWW's own dev-block correlation (real DXY vs MNQ same-day return).
Not a new hypothesis, no variant-budget cost (RESEARCH_RULES.md 0.14 -- a
diagnostic on an already-closed result, matching this session's own
established convention for RRRRRR/TTTTTT).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.features.significance import block_bootstrap_correlation
from scripts.phase5_hypothesis_wwwwww_real_dxy_mnq import build_dataset


def main():
    full = build_dataset(date(2020, 1, 1), date(2024, 12, 31))
    full["year"] = full["date"].dt.year
    for yr, grp in full.groupby("year"):
        if len(grp) < 30:
            continue
        r = block_bootstrap_correlation(grp["dollar_change"].tolist(), grp["mnq_return"].tolist(), block_size=1)
        print(f"{yr}: n={len(grp)}  r={r.point_estimate:+.4f}  p={r.p_value:.4f}  "
              f"{'sig' if r.p_value < 0.05 else 'ns'}")


if __name__ == "__main__":
    main()
