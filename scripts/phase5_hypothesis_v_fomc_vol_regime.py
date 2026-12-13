"""Phase 5 -- Hypothesis V (pre/post-FOMC volatility compression-expansion
on MNQ) test. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_V_PREREGISTRATION.md`. Reuses XAU/USD Hypothesis
H12's own proven construction (this project's single strongest statistical
result, later generalized cleanly to NFP as XAU/USD H30), applied to MNQ
for the first time. Nothing here may be adjusted based on the result
(RESEARCH_RULES.md 0.20).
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

# Same 31 verified FOMC dates already used and confirmed for Hypothesis F
# (reports/PHASE5_HYPOTHESIS_F_RESULTS.md) -- reused, not re-verified from
# scratch, per RESEARCH_RULES.md 0.11.
FOMC_DATES = {
    # 2020
    "2020-01-29", "2020-04-29", "2020-06-10", "2020-07-29", "2020-09-16", "2020-11-05", "2020-12-16",
    # 2021
    "2021-01-27", "2021-03-17", "2021-04-28", "2021-06-16", "2021-07-28", "2021-09-22", "2021-11-03", "2021-12-15",
    # 2022
    "2022-01-26", "2022-03-16", "2022-05-04", "2022-06-15", "2022-07-27", "2022-09-21", "2022-11-02", "2022-12-14",
    # 2023
    "2023-02-01", "2023-03-22", "2023-05-03", "2023-06-14", "2023-07-26", "2023-09-20", "2023-11-01", "2023-12-13",
}


def window_vol(df: pd.DataFrame, lo_hour: float, hi_hour: float) -> pd.Series:
    """Std of 1-minute log returns within [lo_hour, hi_hour) NY local time, per calendar day.
    Identical construction to XAU/USD H12's own `window_vol` helper."""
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

    pre_vol = window_vol(df, 13.0, 14.0)
    post_vol = window_vol(df, 14.0, 15.0)

    weekday_by_date = df.drop_duplicates("ny_date").set_index("ny_date")["weekday"]
    combined = pd.DataFrame({"pre_vol": pre_vol, "post_vol": post_vol}).dropna()
    combined["weekday"] = weekday_by_date.reindex(combined.index)
    combined = combined[combined["weekday"].isin(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])]
    combined["diff"] = combined["post_vol"] - combined["pre_vol"]
    combined["is_fomc"] = [str(d) in FOMC_DATES for d in combined.index]

    diff_fomc = combined.loc[combined["is_fomc"], "diff"]
    diff_non_fomc = combined.loc[~combined["is_fomc"], "diff"]
    print(f"  FOMC days with valid pre/post windows: {len(diff_fomc):,} (of {len(FOMC_DATES)})")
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
        hypothesis_id="H_V_fomc_vol_regime",
        description="Pre(13-14 ET)/Post(14-15 ET) realized-vol difference-in-differences, FOMC vs non-FOMC "
                    "weekdays, sign-gated -- MNQ analog of XAU/USD Hypothesis H12/H30",
        parameters={"sample_start": str(SAMPLE_START), "sample_end": str(SAMPLE_END),
                     "pre_window": "13-14 ET", "post_window": "14-15 ET"},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(diff_fomc),
        sharpe_ratio=None,
        return_series=diff_fomc.tolist(),
        return_series_horizon="fomc_pre_post_vol_diff",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
