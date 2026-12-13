"""Year-by-year replication check on the wide-spread subgroup of the
prior-day-breakout spread-conditioning screen (v22.192, MARGINAL) --
justified by its own full sign consistency across all 6 pooled cells
and one individually-significant validation cell, mirroring the
established precedent (v19.21, v22.49-50) for checking a candidate this
close before drawing further conclusions.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import (
    build_ny_session,
    build_prior_day_levels,
)
from xauusd_prior_day_breakout_evidence_gathering import find_breakouts
from xauusd_spread_spike_direction_evidence_gathering import build_signal as build_spread_signal

BLOCK_SIZE = 30
HORIZON_MIN = 5
YEARS = list(range(2020, 2026))


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    ny = build_prior_day_levels(ny)
    spread_signal = build_spread_signal(full)
    ny["spread_z"] = spread_signal["spread_z"].reindex(ny.index)
    log_close = np.log(ny["close"])

    print(f"\nYear-by-year replication, {HORIZON_MIN}-minute horizon, WIDE-spread subgroup only:")
    print(f"{'Year':<6}{'n':>6}{'mean_signed':>16}{'p':>10}  Lean")
    for year in YEARS:
        block = ny[pd.to_datetime(ny["trade_date"]).dt.year == year]
        marked = find_breakouts(block)
        events = marked[(marked["break_dir"] != 0) & np.isfinite(marked["spread_z"])].copy()
        if len(events) < 20:
            print(f"{year:<6}{len(events):>6}  too few events, skipping")
            continue
        threshold_hi = events["spread_z"].quantile(2 / 3)
        wide = events[events["spread_z"] >= threshold_hi]
        fwd = log_close.shift(-HORIZON_MIN) - log_close
        sub_fwd = fwd.reindex(wide.index).dropna()
        e = wide.loc[sub_fwd.index]
        if len(sub_fwd) < 20:
            print(f"{year:<6}{len(sub_fwd):>6}  too few usable events, skipping")
            continue
        signed = (sub_fwd * e["break_dir"]).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else ""
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"{year:<6}{len(signed):>6}{res.point_estimate:>16.6f}{res.p_value:>10.4f}  {lean} {sig}")


if __name__ == "__main__":
    main()
