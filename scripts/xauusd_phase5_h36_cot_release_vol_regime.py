"""XAU/USD Phase 5 -- Hypothesis H36 (pre/post-COT-release volatility
compression-expansion) test. Implements EXACTLY the frozen pre-registration
in `reports/XAUUSD_PHASE5_HYPOTHESIS_H36_PREREGISTRATION.md`. Nothing here
may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.xauusd_corpus import load_range, to_session_time
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"


def window_vol(df: pd.DataFrame, lo_hour: float, hi_hour: float) -> pd.Series:
    """Std of 1-minute log returns within [lo_hour, hi_hour) NY local time, per calendar day."""
    in_window = (df["ny_hour_min"] >= lo_hour) & (df["ny_hour_min"] < hi_hour)
    w = df[in_window].copy()
    w["logret"] = np.log(w["close"] / w["close"].shift(1))
    w.loc[w.groupby("ny_date").cumcount() == 0, "logret"] = np.nan
    return w.groupby("ny_date")["logret"].std()


def main():
    print(f"Loading {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    df["ny_time"] = to_session_time(df, "America/New_York")
    df["ny_date"] = df["ny_time"].dt.date
    df["ny_hour_min"] = df["ny_time"].dt.hour + df["ny_time"].dt.minute / 60
    df["weekday"] = df["ny_time"].dt.day_name()

    pre_vol = window_vol(df, 14.5, 15.5)
    post_vol = window_vol(df, 15.5, 16.5)

    weekday_by_date = df.drop_duplicates("ny_date").set_index("ny_date")["weekday"]
    combined = pd.DataFrame({"pre_vol": pre_vol, "post_vol": post_vol}).dropna()
    combined["weekday"] = weekday_by_date.reindex(combined.index)
    combined = combined[combined["weekday"].isin(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])]
    combined["diff"] = combined["post_vol"] - combined["pre_vol"]
    combined["is_friday"] = combined["weekday"] == "Friday"

    diff_fri = combined.loc[combined["is_friday"], "diff"]
    diff_other = combined.loc[~combined["is_friday"], "diff"]
    print(f"  Fridays with valid pre/post windows: {len(diff_fri):,}")
    print(f"  Mon-Thu with valid pre/post windows: {len(diff_other):,}")
    print(f"  mean diff (Fri) = {diff_fri.mean():+.6f}   mean diff (Mon-Thu) = {diff_other.mean():+.6f}")

    print("\n" + "=" * 70)
    print("GATE 1 -- difference-in-differences: (post-pre vol on Fridays) vs (post-pre vol on Mon-Thu)")
    print("=" * 70)
    result = block_bootstrap_difference(
        diff_fri.tolist(), diff_other.tolist(),
        block_size_a=3, block_size_b=5, n_bootstrap=2000, seed=0,
    )
    print(f"  diff-in-diff={result.point_estimate:+.6f}  CI=[{result.ci_low:+.6f}, {result.ci_high:+.6f}]  "
          f"p={result.p_value:.4f}")

    if not result.significant_at_05:
        decision, reason = "FALSIFIED", f"p={result.p_value:.4f} >= 0.05"
    elif result.point_estimate <= 0:
        decision, reason = "FALSIFIED (wrong-signed)", \
            f"p={result.p_value:.4f} < 0.05 but diff-in-diff={result.point_estimate:+.6f} is NOT positive, opposite the predicted compression-then-expansion direction"
    else:
        decision, reason = "SUPPORTED, DESCRIPTIVE ONLY (no Category B/C -- see pre-registration Section 4, no options data owned, and a disclosed Friday-vs-COT confound this construction cannot separate)", \
            f"p={result.p_value:.4f} < 0.05 and diff-in-diff={result.point_estimate:+.6f} is positive, matching the predicted direction"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H36_cot_release_vol_regime",
        description="Pre(14:30-15:30 ET)/Post(15:30-16:30 ET) realized-vol difference-in-differences, "
                    "Friday (weekly COT release) vs Mon-Thu, sign-gated -- third generalization of the "
                    "scheduled-information-arrival vol regime pattern (H12 FOMC, H30 NFP)",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "pre_window": "14:30-15:30 ET",
                    "post_window": "15:30-16:30 ET"},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=result.n_observations,
        sharpe_ratio=None,
        return_series=diff_fri.tolist(),
        return_series_horizon="cot_pre_post_vol_diff",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
