"""Phase 5 -- Hypothesis AA (post-NVIDIA-earnings volatility regime on
MNQ) test. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_AA_PREREGISTRATION.md`. Genuinely MNQ-native
(single-constituent concentration risk), sourced fresh via WebSearch, not
ported from the XAU/USD track. Nothing here may be adjusted based on the
result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from engine.variant_budget import log_trial

SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2023, 12, 31)
NVDA_DATES_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "nvda_earnings_dates.csv"


def window_vol(df: pd.DataFrame, lo_hour: float, hi_hour: float) -> pd.Series:
    """Std of 1-minute log returns within [lo_hour, hi_hour) NY local time, per calendar day."""
    in_window = (df["ny_hour_min"] >= lo_hour) & (df["ny_hour_min"] < hi_hour)
    w = df[in_window].copy()
    w["logret"] = np.log(w["close"] / w["close"].shift(1))
    w.loc[w.groupby("ny_date").cumcount() == 0, "logret"] = np.nan
    return w.groupby("ny_date")["logret"].std()


def main():
    print(f"Loading MNQ continuous front-month {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    df = df.copy()
    ny_index = df.index.tz_convert("America/New_York")
    df["ny_date"] = ny_index.date
    df["ny_hour_min"] = ny_index.hour + ny_index.minute / 60
    df["weekday"] = ny_index.day_name()
    print(f"  {len(df):,} minute bars loaded")

    nvda_df = pd.read_csv(NVDA_DATES_PATH)
    nvda_dates_all = pd.to_datetime(nvda_df["earnings_release_date"]).dt.date
    nvda_dates = {d for d in nvda_dates_all if SAMPLE_START <= d <= SAMPLE_END}
    print(f"  {len(nvda_dates)} NVIDIA earnings-release dates within sample period (of {len(nvda_dates_all)} total)")

    pre_vol = window_vol(df, 15.0, 16.0)   # 15:00-16:00 ET
    post_vol = window_vol(df, 16.0, 17.5)  # 16:00-17:30 ET

    weekday_by_date = df.drop_duplicates("ny_date").set_index("ny_date")["weekday"]
    combined = pd.DataFrame({"pre_vol": pre_vol, "post_vol": post_vol}).dropna()
    combined["weekday"] = weekday_by_date.reindex(combined.index)
    combined = combined[combined["weekday"].isin(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])]
    combined["diff"] = combined["post_vol"] - combined["pre_vol"]
    combined["is_nvda"] = combined.index.isin(nvda_dates)

    diff_nvda = combined.loc[combined["is_nvda"], "diff"]
    diff_non_nvda = combined.loc[~combined["is_nvda"], "diff"]
    print(f"  NVDA-earnings days with valid pre/post windows: {len(diff_nvda):,} (of {len(nvda_dates)})")
    print(f"  Non-NVDA-earnings weekdays: {len(diff_non_nvda):,}")
    print(f"  mean diff (NVDA) = {diff_nvda.mean():+.6f}   mean diff (non-NVDA) = {diff_non_nvda.mean():+.6f}")

    print("\n" + "=" * 70)
    print("GATE 1 -- difference-in-differences: (post-pre vol on NVDA-earnings days) vs (post-pre vol on other days)")
    print("=" * 70)
    result = block_bootstrap_difference(
        diff_nvda.tolist(), diff_non_nvda.tolist(),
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
        decision, reason = "SUPPORTED, DESCRIPTIVE ONLY (no Category B/C -- see pre-registration Section 4, no options data owned)", \
            f"p={result.p_value:.4f} < 0.05 and diff-in-diff={result.point_estimate:+.6f} is positive, matching the predicted direction"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    trial = log_trial(
        hypothesis_id="H_AA_nvda_earnings_vol_regime",
        description="Pre(15-16 ET)/Post(16-17:30 ET) realized-vol difference-in-differences, NVIDIA-earnings "
                    "days vs other weekdays, sign-gated -- genuinely MNQ-native single-constituent "
                    "concentration-risk mechanism, sourced fresh, not ported from XAU/USD",
        parameters={"sample_start": str(SAMPLE_START), "sample_end": str(SAMPLE_END),
                     "pre_window": "15-16 ET", "post_window": "16-17:30 ET"},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(diff_nvda),
        sharpe_ratio=None,
        return_series=diff_nvda.tolist(),
        return_series_horizon="nvda_earnings_pre_post_vol_diff",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
