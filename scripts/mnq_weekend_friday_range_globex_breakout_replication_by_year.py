"""Year-by-year replication check on the MNQ weekend Friday-range/Globex
-breakout screen -- required escalation per Part I Sec 10 given the
pooled result's own suspicious shape (development leans the OPPOSITE
direction, non-significant; validation leans FADE, significant at 30m
/60m) -- exactly the asymmetry this program's own standing discipline
flags before any conclusion is drawn.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_weekend_friday_range_globex_breakout_evidence_gathering import prepare, find_weekend_breakouts

HORIZON_MIN = 60
BLOCK_SIZE = 10


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    prepared = prepare(full)

    print(f"\n{'=' * 90}\nYear-by-year replication, {HORIZON_MIN}-minute horizon (FADE direction)\n{'=' * 90}")
    log_close = np.log(prepared["close"])
    fwd = log_close.shift(-HORIZON_MIN) - log_close
    for year in range(2020, 2026):
        block = prepared[prepared.index.year == year]
        marked = find_weekend_breakouts(block)
        events = marked[marked["break_dir"] != 0]
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        fade_signed = (sub_fwd * (-e["break_dir"])).tolist()
        if len(fade_signed) < 10:
            print(f"  {year}: too few events ({len(fade_signed)}), skipping")
            continue
        res = block_bootstrap_mean(fade_signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else "n.s."
        lean = "FADE" if res.point_estimate > 0 else "CONTINUATION"
        print(f"  {year}: n={len(fade_signed):>3} mean={res.point_estimate:+.6f} p={res.p_value:.4f} [{sig}] ({lean})")


if __name__ == "__main__":
    main()
