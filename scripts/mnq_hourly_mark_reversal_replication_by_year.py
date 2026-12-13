"""Mandatory due-diligence year-by-year replication check on the hourly-
mark reversal candidate (v22.57): development cleared significance at
ALL THREE horizons (a rare, strong result in this program's own record),
and validation cleared one horizon while staying correctly signed at all
three -- genuinely promising, but per this program's own repeatedly-
learned lesson (Part I Sec 10), a pooled two-block pass has more than
once concentrated in one or two unusual years. This check is required
before the result is reported as more than "promising, not yet
confirmed."

Budget-free Discovery-phase replication work (RESEARCH_RULES.md Part II Sec
II.12) -- no additional variant budget consumed.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_hourly_mark_reversal_evidence_gathering import build_signal
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = build_signal(rth)
    log_close = np.log(rth["close"])

    for h in FORWARD_HORIZONS_MIN:
        print(f"\n{'=' * 78}\nHorizon = {h} minutes (HOUR-MARK bars only)\n{'=' * 78}")
        n_reversion, n_sig = 0, 0
        fwd = log_close.shift(-h) - log_close
        for year in YEARS:
            block = rth[(rth.index.year == year) & rth["is_hour_mark"] & (rth["direction"] != 0)]
            if len(block) < 30:
                print(f"  {year}: too few events, skipping")
                continue
            sub_fwd = fwd.reindex(block.index).dropna()
            e = block.loc[sub_fwd.index]
            signed = sub_fwd * e["direction"]
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "REVERSAL" if res.point_estimate < 0 else "CONTINUATION"
            if res.point_estimate < 0:
                n_reversion += 1
            if res.p_value < 0.05:
                n_sig += 1
            print(f"  {year}: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}] ({lean})")
        print(f"\n  {n_reversion}/{len(YEARS)} years reversion-signed; {n_sig}/{len(YEARS)} individually significant.")

    print(f"\n{'=' * 78}\nReplication-check conclusion (not a new hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Checks whether the hour-mark reversal effect holds up year by year, or concentrates in one")
    print("or two unusual years -- required before treating the dev/validation result as more than a")
    print("promising, unconfirmed lead (Part I Sec 10).")


if __name__ == "__main__":
    main()
