"""Phase 5 -- Hypothesis W (pre/post-NFP volatility compression-expansion
on MNQ) test. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_W_PREREGISTRATION.md`. A generalization check on
Hypothesis V (MNQ FOMC vol regime, SUPPORTED), reusing the already-built
NFP release-date calendar (built for XAU/USD Hypothesis H30). Nothing here
may be adjusted based on the result (RESEARCH_RULES.md 0.20).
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
NFP_DATES_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "nfp_release_dates.csv"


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

    nfp_df = pd.read_csv(NFP_DATES_PATH)
    nfp_dates_all = pd.to_datetime(nfp_df["release_date"]).dt.date
    nfp_dates = {d for d in nfp_dates_all if SAMPLE_START <= d <= SAMPLE_END}
    print(f"  {len(nfp_dates)} NFP release dates within sample period (of {len(nfp_dates_all)} total in calendar)")

    pre_vol = window_vol(df, 7.5, 8.5)   # 07:30-08:30 ET
    post_vol = window_vol(df, 8.5, 9.5)  # 08:30-09:30 ET

    weekday_by_date = df.drop_duplicates("ny_date").set_index("ny_date")["weekday"]
    combined = pd.DataFrame({"pre_vol": pre_vol, "post_vol": post_vol}).dropna()
    combined["weekday"] = weekday_by_date.reindex(combined.index)
    combined = combined[combined["weekday"].isin(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])]
    combined["diff"] = combined["post_vol"] - combined["pre_vol"]
    combined["is_nfp"] = combined.index.isin(nfp_dates)

    diff_nfp = combined.loc[combined["is_nfp"], "diff"]
    diff_non_nfp = combined.loc[~combined["is_nfp"], "diff"]
    print(f"  NFP days with valid pre/post windows: {len(diff_nfp):,} (of {len(nfp_dates)})")
    print(f"  Non-NFP weekdays: {len(diff_non_nfp):,}")
    print(f"  mean diff (NFP) = {diff_nfp.mean():+.6f}   mean diff (non-NFP) = {diff_non_nfp.mean():+.6f}")

    print("\n" + "=" * 70)
    print("GATE 1 -- difference-in-differences: (post-pre vol on NFP days) vs (post-pre vol on non-NFP days)")
    print("=" * 70)
    result = block_bootstrap_difference(
        diff_nfp.tolist(), diff_non_nfp.tolist(),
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
        hypothesis_id="H_W_nfp_vol_regime",
        description="Pre(7:30-8:30 ET)/Post(8:30-9:30 ET) realized-vol difference-in-differences, NFP vs "
                    "non-NFP weekdays, sign-gated -- generalization check on Hypothesis V (MNQ FOMC vol regime)",
        parameters={"sample_start": str(SAMPLE_START), "sample_end": str(SAMPLE_END),
                     "pre_window": "7:30-8:30 ET", "post_window": "8:30-9:30 ET"},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(diff_nfp),
        sharpe_ratio=None,
        return_series=diff_nfp.tolist(),
        return_series_horizon="nfp_pre_post_vol_diff",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
