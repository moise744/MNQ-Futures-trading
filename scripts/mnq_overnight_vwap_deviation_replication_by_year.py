"""Deliberate year-by-year replication exception on the overnight-VWAP-
deviation candidate (v22.49, MARGINAL), justified by the same standard
this program has already applied elsewhere (v19.21's own "deliberate
replication exception... given the closeness and consistency, a
year-by-year check was run despite development not formally clearing
significance"): this candidate shows BOTH full temporal sign-consistency
(10/10 cells across dev+validation, v22.49) AND full parameter-grid
sign-consistency (9/9 cells across a 3x3 window/threshold grid, this
session's own robustness check) -- an unusually strong pair of
corroborating signals for a candidate that has not yet cleared the
two-gate standard on its own. This checks whether the pooled/two-block
reversion lean concentrates in one or two unusual years (this program's
own well-documented recurring failure mode) or holds up year by year.

METHODOLOGY: the original (20-day window, 10% extreme threshold)
construction, frozen exactly as first tested (v22.49), split by
individual calendar year 2020-2025, at the 60-minute horizon (the
strongest, most theoretically-motivated horizon from the original
finding).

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
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_vwap_deviation_evidence_gathering import (
    ZSCORE_TRAILING_DAYS,
    compute_overnight_vwap,
)

HORIZON_MIN = 60
BLOCK_SIZE = 5
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date

    print("Computing overnight-session VWAP per trading day...")
    overnight_vwap = compute_overnight_vwap(full)

    daily_open = rth.groupby("trade_date").agg(rth_open=("open", "first"), open_ts=("open", lambda s: s.index[0]))
    daily_open["overnight_vwap"] = daily_open.index.map(overnight_vwap)
    daily_open = daily_open.dropna(subset=["overnight_vwap"])
    daily_open["dev_points"] = daily_open["rth_open"] - daily_open["overnight_vwap"]

    trailing_std = daily_open["dev_points"].rolling(ZSCORE_TRAILING_DAYS, min_periods=ZSCORE_TRAILING_DAYS).std().shift(1)
    daily_open["dev_z"] = daily_open["dev_points"] / trailing_std
    daily_open = daily_open.dropna(subset=["dev_z"])

    log_price = np.log(rth["close"])
    idx = rth.index
    idx_dates = idx.date

    print(f"\n{'Year':>6} {'n_events':>10} {'mean_signed_ret':>18} {'p-value':>10} {'Sig?':>6} {'Lean':>12}")
    print("-" * 70)
    n_reversion, n_sig = 0, 0
    for year in YEARS:
        block = daily_open[(pd.to_datetime(daily_open.index).year == year)]
        if len(block) < 20:
            print(f"{year:>6}  too few observations in this year")
            continue
        extreme_lo = block["dev_z"].quantile(0.10)
        extreme_hi = block["dev_z"].quantile(0.90)
        events = block[(block["dev_z"] <= extreme_lo) | (block["dev_z"] >= extreme_hi)].copy()
        events["direction"] = np.where(events["dev_z"] >= extreme_hi, 1, -1)

        fwd_rets = []
        for d, row in events.iterrows():
            target_ts = row["open_ts"] + pd.Timedelta(minutes=HORIZON_MIN)
            pos = idx.searchsorted(target_ts)
            if pos >= len(idx) or idx_dates[pos] != d:
                continue
            fwd_ret = log_price.iloc[pos] - np.log(row["rth_open"])
            fwd_rets.append(fwd_ret * row["direction"])
        if len(fwd_rets) < 15:
            print(f"{year:>6}  too few events, skipping")
            continue
        res = block_bootstrap_mean(fwd_rets, block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        sig = "YES" if res.p_value < 0.05 else "no"
        lean = "REVERSION" if res.point_estimate < 0 else "CONTINUATION"
        if res.point_estimate < 0:
            n_reversion += 1
        if res.p_value < 0.05:
            n_sig += 1
        print(f"{year:>6} {len(fwd_rets):>10,} {res.point_estimate:>18.6f} {res.p_value:>10.4f} {sig:>6} {lean:>12}")

    print(f"\n{'=' * 70}\nReplication-check conclusion (not a new hypothesis; no variant budget consumed)")
    print("=" * 70)
    print(f"{n_reversion}/{len(YEARS)} years reversion-signed; {n_sig}/{len(YEARS)} individually significant.")
    print("Per-year sample sizes are small (~25-30/year at this decile threshold) -- individual-year")
    print("significance is a high bar; sign consistency across years is the primary signal sought here.")


if __name__ == "__main__":
    main()
