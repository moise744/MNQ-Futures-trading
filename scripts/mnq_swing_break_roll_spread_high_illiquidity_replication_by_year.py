"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.331+)
-- deliberate year-by-year replication exception (matching the established
precedent, e.g. v19.21/v22.49-50/v22.121/v22.246) on the closest cross-
block match found in the swing-break Roll-spread conditioning screen: the
HIGH-illiquidity subgroup's own 15-minute reclaim/fade cell, significant
in BOTH pooled blocks with matching sign (dev p=0.0100, validation
p=0.0120) -- run BEFORE any conclusion is drawn about whether this is a
genuine discrimination or a pooled-block artifact, per Part I Sec 10.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_phaseB_swing_structure_break_evidence_gathering import to_rth, build_signal, SWING_K
from mnq_swing_break_roll_spread_conditioning_evidence_gathering import add_roll_spread

BLOCK_SIZE = 30
HORIZON_MIN = 15
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    sig = build_signal(rth)
    sig = add_roll_spread(sig)

    events_all = sig[(sig["break_dir"] != 0) & sig["roll_spread"].notna()].copy()
    col = f"fwd_ret_signed_{HORIZON_MIN}m"

    print(f"\nHIGH-illiquidity tercile, {HORIZON_MIN}-minute horizon, by individual year")
    print(f"(tercile boundary computed within each YEAR's own event distribution, matching this")
    print(f" program's own within-block-tercile convention)\n")

    for year in YEARS:
        yr_events = events_all[events_all.index.year == year]
        if len(yr_events) < 30:
            print(f"  {year}: too few events (n={len(yr_events)}), skipping")
            continue
        hi = yr_events["roll_spread"].quantile(2 / 3)
        sub = yr_events[yr_events["roll_spread"] >= hi].dropna(subset=[col])
        if len(sub) < 15:
            print(f"  {year}: too few HIGH-illiquidity obs (n={len(sub)}), skipping")
            continue
        ys = sub[col].to_numpy()
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sign = "FADE (contradicts break)" if res.point_estimate < 0 else "CONTINUATION (confirms break)"
        sig_str = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {year}: n={len(sub):,}, mean={res.point_estimate:+.6f} [{sign}], p={res.p_value:.4f} [{sig_str}]")


if __name__ == "__main__":
    main()
