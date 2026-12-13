"""XAU/USD Phase 5 -- Hypothesis H12 (pre/post-FOMC volatility compression-
expansion) test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H12_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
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
FOMC_DATES_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fomc_meeting_dates.csv"


def window_vol(df: pd.DataFrame, lo_hour: float, hi_hour: float) -> pd.Series:
    """Std of 1-minute log returns within [lo_hour, hi_hour) NY local time, per calendar day."""
    in_window = (df["ny_hour_min"] >= lo_hour) & (df["ny_hour_min"] < hi_hour)
    w = df[in_window].copy()
    w["logret"] = np.log(w["close"] / w["close"].shift(1))
    # drop the first observation of each day's window (no valid prior-bar return within the window)
    w.loc[w.groupby("ny_date").cumcount() == 0, "logret"] = np.nan
    return w.groupby("ny_date")["logret"].std()


def main():
    print(f"Loading {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    df["ny_time"] = to_session_time(df, "America/New_York")
    df["ny_date"] = df["ny_time"].dt.date
    df["ny_hour_min"] = df["ny_time"].dt.hour + df["ny_time"].dt.minute / 60
    df["weekday"] = df["ny_time"].dt.day_name()

    fomc_dates = set(pd.read_csv(FOMC_DATES_PATH)["fomc_statement_date"].astype("datetime64[ns]").dt.date)
    print(f"  {len(fomc_dates)} FOMC dates loaded")

    pre_vol = window_vol(df, 13.0, 14.0)
    post_vol = window_vol(df, 14.0, 15.0)

    weekday_by_date = df.drop_duplicates("ny_date").set_index("ny_date")["weekday"]
    combined = pd.DataFrame({"pre_vol": pre_vol, "post_vol": post_vol}).dropna()
    combined["weekday"] = weekday_by_date.reindex(combined.index)
    combined = combined[combined["weekday"].isin(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])]
    combined["diff"] = combined["post_vol"] - combined["pre_vol"]
    combined["is_fomc"] = combined.index.isin(fomc_dates)

    diff_fomc = combined.loc[combined["is_fomc"], "diff"]
    diff_non_fomc = combined.loc[~combined["is_fomc"], "diff"]
    print(f"  FOMC days with valid pre/post windows: {len(diff_fomc):,} (of {len(fomc_dates)})")
    print(f"  Non-FOMC weekdays: {len(diff_non_fomc):,}")
    print(f"  mean diff (FOMC) = {diff_fomc.mean():+.6f}   mean diff (non-FOMC) = {diff_non_fomc.mean():+.6f}")

    print("\n" + "=" * 70)
    print("GATE 1 -- difference-in-differences: (post-pre vol on FOMC days) vs (post-pre vol on non-FOMC days)")
    print("=" * 70)
    result = block_bootstrap_difference(
        diff_fomc.tolist(), diff_non_fomc.tolist(),
        block_size_a=3, block_size_b=5, n_bootstrap=2000, seed=0,
    )
    print(f"  diff-in-diff={result.point_estimate:+.6f}  CI=[{result.ci_low:+.6f}, {result.ci_high:+.6f}]  "
          f"p={result.p_value:.4f}")

    gate1_pass = result.significant_at_05 and result.point_estimate > 0
    if not result.significant_at_05:
        decision, reason = "FALSIFIED", f"p={result.p_value:.4f} >= 0.05"
    elif result.point_estimate <= 0:
        decision, reason = "FALSIFIED (wrong-signed)", \
            f"p={result.p_value:.4f} < 0.05 but diff-in-diff={result.point_estimate:+.6f} is NOT positive, opposite the predicted compression-then-expansion direction"
    else:
        decision, reason = "SUPPORTED, DESCRIPTIVE ONLY (no Category B/C -- see pre-registration Section 3, no options data owned)", \
            f"p={result.p_value:.4f} < 0.05 and diff-in-diff={result.point_estimate:+.6f} is positive, matching the predicted direction"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H12_fomc_vol_regime",
        description="Pre(13-14 ET)/Post(14-15 ET) realized-vol difference-in-differences, FOMC vs non-FOMC weekdays, sign-gated",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "pre_window": "13-14 ET", "post_window": "14-15 ET"},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=result.n_observations,
        sharpe_ratio=None,
        return_series=diff_fomc.tolist(),
        return_series_horizon="fomc_pre_post_vol_diff",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
