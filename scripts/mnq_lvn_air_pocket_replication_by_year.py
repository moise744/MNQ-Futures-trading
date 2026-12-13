"""Immediate year-by-year replication check on the LVN air-pocket crossing
screen (v22.171+): validation cleared significance at ALL 3 horizons, but
with the OPPOSITE sign from development -- an even more suspicious shape
than the ordinary same-sign dev-insignificant/validation-significant
asymmetry Part I Sec 10 already flags for escalation. Per this program's
own standing discipline, checked immediately, before any conclusion.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_lvn_air_pocket_crossing_evidence_gathering import (
    build_lvn_crossings,
    compute_daily_lvn,
)

BLOCK_SIZE = 30
HORIZON_MIN = 15
YEARS = list(range(2020, 2026))


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date

    lvn_by_day = compute_daily_lvn(rth)
    rth = build_lvn_crossings(rth, lvn_by_day)
    log_close = np.log(rth["close"])
    fwd = log_close.shift(-HORIZON_MIN) - log_close

    print(f"\nYear-by-year replication, {HORIZON_MIN}-minute horizon:")
    print(f"{'Year':<6}{'n':>6}{'mean_signed':>16}{'p':>10}  Lean")
    for year in YEARS:
        block = rth[(rth.index.year == year)]
        events = block[block["lvn_cross_dir"] != 0]
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        if len(sub_fwd) < 20:
            print(f"{year:<6}{len(sub_fwd):>6}  too few events, skipping")
            continue
        signed = (sub_fwd * e["lvn_cross_dir"]).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else ""
        lean = "PASS-THROUGH" if res.point_estimate > 0 else "MAGNET/FILL"
        print(f"{year:<6}{len(signed):>6}{res.point_estimate:>16.6f}{res.p_value:>10.4f}  {lean} {sig}")


if __name__ == "__main__":
    main()
