"""Year-by-year replication check on the XAU/USD weekend gap-fill screen
(xauusd_weekend_gap_fill_evidence_gathering.py) -- required per RESEARCH_RULES.md
Part I Sec 10's own standing rule: a dev-insignificant/validation-significant
asymmetry is checked against a genuine per-year split BEFORE being reported
as encouraging, not after. The pooled result found CONTRADICTS gap-fill
(gap-and-go continuation), significant only in validation (p=0.0007).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session
from xauusd_weekend_gap_fill_evidence_gathering import build_daily, build_weekend_events, BLOCK_SIZE


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    daily = build_daily(ny)
    events = build_weekend_events(daily)
    events = events[events["gap"] != 0]

    print(f"\n{'=' * 78}\nYear-by-year replication\n{'=' * 78}")
    for year in range(2020, 2026):
        yr = events[events.index.year == year]
        signed = (yr["mon_ret"] * -np.sign(yr["gap"])).tolist()
        if len(signed) < 10:
            print(f"  {year}: n={len(signed)} (too few, skipped)")
            continue
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "gap-fill" if res.point_estimate > 0 else "gap-and-go"
        print(f"  {year}: n={len(signed)}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


if __name__ == "__main__":
    main()
