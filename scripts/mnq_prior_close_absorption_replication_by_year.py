"""Year-by-year replication check on the prior-close absorption screen --
required escalation given the pooled result's own genuinely mixed shape
(development decisively favors CONTINUATION at all 3 horizons; validation's
own only-significant cell, 5m, favors the OPPOSITE direction, FADE, while
10m/15m are null)."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_prior_close_absorption_evidence_gathering import (
    build_prior_day_close, compute_vol_ratio, find_absorption_tests, HIGH_VOLUME_TERCILE,
)

BLOCK_SIZE = 30
HORIZON_MIN = 5  # the only horizon that showed significance in either block


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = build_prior_day_close(rth)
    rth = compute_vol_ratio(rth)

    print(f"\n{'=' * 90}\nYear-by-year replication, {HORIZON_MIN}-minute horizon (CONTINUATION direction)\n{'=' * 90}")
    for year in range(2020, 2026):
        block = rth[rth.index.year == year]
        if len(block) < 1000:
            print(f"  {year}: too few bars, skipping")
            continue
        vol_thresh = block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
        marked = find_absorption_tests(block, vol_thresh)
        events = marked[marked["test_dir"] != 0]
        if len(events) < 20:
            print(f"  {year}: too few events ({len(events)}), skipping")
            continue
        log_close = np.log(block["close"])
        fwd = log_close.shift(-HORIZON_MIN) - log_close
        fwd_events = fwd.reindex(events.index)
        signed = (fwd_events * events["test_dir"]).dropna().tolist()  # CONTINUATION direction
        if len(signed) < 20:
            print(f"  {year}: too few resolved events, skipping")
            continue
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else "n.s."
        lean = "CONTINUATION" if res.point_estimate > 0 else "FADE"
        print(f"  {year}: n={len(signed):>4} mean={res.point_estimate:+.6f} p={res.p_value:.4f} [{sig}] ({lean})")


if __name__ == "__main__":
    main()
