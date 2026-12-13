"""XAU/USD Phase 5 -- Hypothesis H13 (seasonal physical-demand pattern)
test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H13_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2003-05-05"
SAMPLE_END = "2018-12-31"
SEASONAL_MONTHS = {9, 10, 11, 1, 2}  # Sep, Oct, Nov, Jan, Feb


def run_test(monthly: pd.DataFrame, label: str):
    seasonal = monthly.loc[monthly["month"].isin(SEASONAL_MONTHS), "monthly_return"]
    other = monthly.loc[~monthly["month"].isin(SEASONAL_MONTHS), "monthly_return"]
    result = block_bootstrap_difference(seasonal.tolist(), other.tolist(), block_size_a=3, block_size_b=3,
                                         n_bootstrap=2000, seed=0)
    print(f"  [{label}] n_seasonal={len(seasonal)}  n_other={len(other)}  "
          f"mean_seasonal={seasonal.mean():+.4f}  mean_other={other.mean():+.4f}  "
          f"diff={result.point_estimate:+.4f}  CI=[{result.ci_low:+.4f}, {result.ci_high:+.4f}]  p={result.p_value:.4f}")
    return result


def main():
    print(f"Loading {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    monthly = resample(df, "M")[["timestamp", "close"]].reset_index(drop=True)
    monthly["monthly_return"] = monthly["close"].diff()
    monthly["month"] = monthly["timestamp"].dt.month
    monthly["year"] = monthly["timestamp"].dt.year
    monthly = monthly.dropna(subset=["monthly_return"]).reset_index(drop=True)
    print(f"  {len(monthly):,} monthly observations")

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY) -- full sample, seasonal (Sep/Oct/Nov/Jan/Feb) vs other months")
    print("=" * 70)
    primary = run_test(monthly, "FULL SAMPLE 2003-2018")

    gate1_pass = primary.significant_at_05 and primary.point_estimate > 0
    if not primary.significant_at_05:
        decision, reason = "FALSIFIED", f"p={primary.p_value:.4f} >= 0.05"
    elif primary.point_estimate <= 0:
        decision, reason = "FALSIFIED (wrong-signed)", \
            f"p={primary.p_value:.4f} < 0.05 but diff={primary.point_estimate:+.4f} is NOT positive, opposite the predicted direction"
    else:
        decision, reason = "SUPPORTED", f"p={primary.p_value:.4f} < 0.05 and diff={primary.point_estimate:+.4f} is positive"

    print("\n" + "=" * 70)
    print("SECONDARY (reported, non-gating) -- split-sample stability check")
    print("=" * 70)
    early = monthly[monthly["year"] <= 2010]
    late = monthly[monthly["year"] >= 2011]
    run_test(early, "EARLY HALF 2003-2010")
    run_test(late, "LATE HALF 2011-2018")

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly -- based on PRIMARY full-sample test only)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H13_seasonal_demand",
        description="Seasonal (Sep/Oct/Nov/Jan/Feb) vs other-month return difference, sign-gated, full development block",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "seasonal_months": sorted(SEASONAL_MONTHS)},
        fold_or_split="development_2003_2018",
        phase="5",
        n_bets=primary.n_observations,
        sharpe_ratio=None,
        return_series=monthly.loc[monthly["month"].isin(SEASONAL_MONTHS), "monthly_return"].tolist(),
        return_series_horizon="1_month",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
