"""Robustness/parameter-perturbation check on the overnight-VWAP-deviation
candidate (v22.49, MARGINAL -- the cleanest sign-consistent shape found in
this program's own independent-edge search, but not yet two-gate-passing).
Per Part I Sec 11 / Part II Sec II.7's own threshold-artifact-risk
discipline: before investing further in a candidate, check whether its
own effect holds across a reasonable range of parameter choices, or
whether the originally-chosen combination (20-day trailing z-score
window, top/bottom 10% extreme threshold) was an isolated peak.

METHODOLOGY: a small, pre-specified grid -- z-score window in {10, 20,
30} trading days, extreme threshold in {5%, 10%, 15%} -- tested on the
POOLED 2020-2025 sample at the 60-minute horizon (the strongest, most
theoretically-motivated horizon from the original finding, where the
proposed "slow-building correction" mechanism should be most visible).
This is a stability check on an already-disclosed MARGINAL candidate, not
a fresh hypothesis test and not an attempt to find a better-looking
result -- the original (20-day, 10%) cell's own already-reported numbers
are not re-derived here, only compared against its neighbors.

Budget-free Discovery-phase robustness work (RESEARCH_RULES.md Part II Sec II.12)
-- no additional variant budget consumed. Reuses `compute_overnight_vwap`
from v22.49 verbatim (Part II Sec II.8).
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
from mnq_overnight_vwap_deviation_evidence_gathering import compute_overnight_vwap

HORIZON_MIN = 60
BLOCK_SIZE = 5
WINDOW_GRID = [10, 20, 30]
PERCENTILE_GRID = [0.05, 0.10, 0.15]
FULL_START, FULL_END = "2020-01-01", "2025-12-31"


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

    log_price = np.log(rth["close"])
    idx = rth.index
    idx_dates = idx.date

    print(f"\n{'Window':>8} {'Pctile':>8} {'n_events':>10} {'mean_signed_ret':>18} {'p-value':>10} {'Sig?':>6} {'Lean':>12}")
    print("-" * 78)
    for window in WINDOW_GRID:
        trailing_std = daily_open["dev_points"].rolling(window, min_periods=window).std().shift(1)
        dev_z = daily_open["dev_points"] / trailing_std
        for pct in PERCENTILE_GRID:
            valid = daily_open.assign(dev_z=dev_z).dropna(subset=["dev_z"])
            lo = valid["dev_z"].quantile(pct)
            hi = valid["dev_z"].quantile(1 - pct)
            events = valid[(valid["dev_z"] <= lo) | (valid["dev_z"] >= hi)].copy()
            events["direction"] = np.where(events["dev_z"] >= hi, 1, -1)

            fwd_rets = []
            for d, row in events.iterrows():
                target_ts = row["open_ts"] + pd.Timedelta(minutes=HORIZON_MIN)
                pos = idx.searchsorted(target_ts)
                if pos >= len(idx) or idx_dates[pos] != d:
                    continue
                fwd_ret = log_price.iloc[pos] - np.log(row["rth_open"])
                fwd_rets.append(fwd_ret * row["direction"])
            if len(fwd_rets) < 30:
                print(f"{window:>8} {pct:>8.0%} {'(too few)':>10}")
                continue
            res = block_bootstrap_mean(fwd_rets, block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
            sig = "YES" if res.p_value < 0.05 else "no"
            lean = "REVERSION" if res.point_estimate < 0 else "CONTINUATION"
            marker = "  <-- original" if (window == 20 and pct == 0.10) else ""
            print(f"{window:>8} {pct:>8.0%} {len(fwd_rets):>10,} {res.point_estimate:>18.6f} "
                  f"{res.p_value:>10.4f} {sig:>6} {lean:>12}{marker}")

    print(f"\n{'=' * 78}\nRobustness-check conclusion (not a new hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Pooled 2020-2025, 60-minute horizon, 9-cell grid (window x extreme-threshold). Checks whether")
    print("the original (20-day, 10%) cell's own reversion lean is a stable region or an isolated peak.")


if __name__ == "__main__":
    main()
