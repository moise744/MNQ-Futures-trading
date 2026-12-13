"""Mandatory year-by-year replication check on the XAU/USD prior-day
breakout screen (v22.54): development was NOT significant but validation
WAS significant at 5m/10m -- precisely the dev-insignificant/validation-
significant asymmetry Part I Sec 10 flags as suspicious (the same shape
that turned out to be single-year-driven in this program's own MNQ
day-of-week Monday screen, v19.12, and the FX program's own EUR/USD
Hypothesis OO). This is not optional scrutiny -- it is required before
this result can be reported as encouraging in either direction.

Budget-free Discovery-phase replication work (RESEARCH_RULES.md Part II Sec
II.12) -- no additional variant budget consumed.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session
from xauusd_liquidity_sweep_failure_reclaim_evidence_gathering import build_prior_day_levels
from xauusd_prior_day_breakout_evidence_gathering import find_breakouts

FORWARD_HORIZONS_MIN = [5, 10]  # the two horizons that showed validation significance
BLOCK_SIZE = 30
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    ny = build_prior_day_levels(ny)
    ny = find_breakouts(ny)
    log_close = np.log(ny["close"])

    for h in FORWARD_HORIZONS_MIN:
        print(f"\n{'=' * 78}\nHorizon = {h} minutes\n{'=' * 78}")
        n_continuation, n_sig = 0, 0
        for year in YEARS:
            block = ny[pd.to_datetime(ny["trade_date"]).dt.year == year]
            events = block[block["break_dir"] != 0]
            if len(events) < 30:
                print(f"  {year}: too few events, skipping")
                continue
            fwd = log_close.shift(-h) - log_close
            sub_fwd = fwd.reindex(events.index).dropna()
            e = events.loc[sub_fwd.index]
            signed = sub_fwd * e["break_dir"]
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
            if res.point_estimate > 0:
                n_continuation += 1
            if res.p_value < 0.05:
                n_sig += 1
            print(f"  {year}: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}] ({lean})")
        print(f"\n  {n_continuation}/{len(YEARS)} years continuation-signed; {n_sig}/{len(YEARS)} individually significant.")

    print(f"\n{'=' * 78}\nReplication-check conclusion (not a new hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Checks whether the validation block's own significance concentrates in one or two years, or")
    print("holds up year by year -- required before this result is reported as encouraging (Part I Sec 10).")


if __name__ == "__main__":
    main()
