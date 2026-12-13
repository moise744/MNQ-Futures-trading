"""XAU/USD Phase 5 -- Hypothesis H30 (pre/post-NFP volatility compression-
expansion) test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H30_PREREGISTRATION.md`. Reuses H12's own
`window_vol` construction with shifted clock windows (8:30am ET NFP release
vs. 2:00pm ET FOMC statement). Nothing here may be adjusted based on the
result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import deflated_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_difference
from engine.xauusd_corpus import load_range, to_session_time
from engine.xauusd_variant_budget import load_all_trials, log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
NFP_DATES_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "nfp_release_dates.csv"


def window_vol(df: pd.DataFrame, lo_hour: float, hi_hour: float) -> pd.Series:
    """Std of 1-minute log returns within [lo_hour, hi_hour) NY local time, per calendar day.
    Identical to H12's own helper."""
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

    nfp_dates = set(pd.read_csv(NFP_DATES_PATH)["release_date"].astype("datetime64[ns]").dt.date)
    nfp_dates = {d for d in nfp_dates if pd.Timestamp(SAMPLE_START) <= pd.Timestamp(d) <= pd.Timestamp(SAMPLE_END)}
    print(f"  {len(nfp_dates)} NFP release dates loaded (within sample period)")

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
        decision, reason = "SUPPORTED, DESCRIPTIVE ONLY (no Category B/C -- see pre-registration Section 5, no options data owned)", \
            f"p={result.p_value:.4f} < 0.05 and diff-in-diff={result.point_estimate:+.6f} is positive, matching the predicted direction"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    logged_series = diff_nfp.tolist()
    log_trial(
        hypothesis_id="XAU_H30_nfp_vol_regime",
        description="Pre(7:30-8:30 ET)/Post(8:30-9:30 ET) realized-vol difference-in-differences, NFP vs non-NFP weekdays, sign-gated, generalization check on H12",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "pre_window": "7:30-8:30 ET", "post_window": "8:30-9:30 ET"},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=result.n_observations,
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="nfp_pre_post_vol_diff",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")

    print("\n" + "=" * 70)
    print("DSR CHECK (mandatory per standing requirement)")
    print("=" * 70)
    trials = load_all_trials()
    trial_sharpes = [sharpe_ratio(t.return_series) for t in trials if t.return_series and len(t.return_series) >= 3]
    n_trials = len(trials)
    if len(logged_series) >= 3 and np.std(logged_series) > 0:
        dsr = deflated_sharpe_ratio(logged_series, trial_sharpes, n_trials=n_trials)
        print(f"  H30 Sharpe = {dsr.sharpe_ratio:+.5f}")
        print(f"  Naive PSR (vs SR=0) = {dsr.psr_result.psr:.4f}")
        print(f"  Expected max SR under null (N={n_trials}) = {dsr.expected_max_sharpe_under_null:+.5f}")
        print(f"  DSR = {dsr.dsr:.4f}")


if __name__ == "__main__":
    main()
