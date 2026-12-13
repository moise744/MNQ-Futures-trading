"""Deliberate year-by-year replication exception for the XAU/USD Three
White Soldiers/Black Crows screen (xauusd_three_soldiers_crows_evidence_
gathering.py), justified by the established precedent (v19.21, v22.49/
50): the pooled validation result at 10m (p=0.0533) is close enough to
significance, AND the sign is consistent across all cells tested on
BOTH instruments (MNQ dev, MNQ val 10m/15m, XAU dev all 3, XAU val all
3), to warrant checking year-by-year before concluding, rather than
mechanically applying the "not escalated unless both gates pass" default.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from mnq_three_soldiers_crows_evidence_gathering import find_patterns, BLOCK_SIZE
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

HORIZON = 10


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    marked = find_patterns(ny)
    log_close = np.log(marked["close"])
    fwd = log_close.shift(-HORIZON) - log_close

    print(f"\n{'=' * 78}\nYear-by-year replication, 10-minute horizon\n{'=' * 78}")
    for year in range(2020, 2026):
        yr_mask = (marked.index.year == year) & (marked["pattern_dir"] != 0)
        events = marked.loc[yr_mask]
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = (sub_fwd * e["pattern_dir"]).tolist()
        if len(signed) < 30:
            print(f"  {year}: n={len(signed)} (too few, skipped)")
            continue
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "continuation" if res.point_estimate > 0 else "reversal"
        print(f"  {year}: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


if __name__ == "__main__":
    main()
