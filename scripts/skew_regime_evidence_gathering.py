"""Discovery-phase evidence-gathering for the CBOE SKEW tail-risk-hedging-
demand candidate (`GENUINELY_NEW_MECHANISM_FAMILIES_2026-08-07.md`
Candidate 2). Distinct from the already-tested-and-falsified VIX-level
regime candidate (`VIX_REGIME_EVIDENCE_GATHERING.md`): SKEW measures the
relative price of far out-of-the-money puts vs. calls (tail-hedging
demand), not the overall level of expected volatility -- two days can have
identical VIX and very different SKEW.

Claim (ScienceDirect: "Skew index: Descriptive analysis, predictive power,
and short-term forecast"; "The SKEW index: Extracting what has been left"):
negative-SKEW-derived tail-risk measures have genuine predictive power for
subsequent market stress/downturns -- i.e., elevated SKEW (more tail-hedge
demand) should precede below-average forward returns (a downside-risk
warning), the opposite direction from Giot's "buy fear" VIX-level claim.

Same method as the VIX regime check, deliberately, for direct
comparability and to apply the same lesson learned there: report the
full-range correlation AND a regime-by-regime breakdown before forming any
conclusion, rather than only checking the extremes.

NOT a pre-registered hypothesis test. Two-stage precedent (evidence-
gathering before any fixed signal definition / variant-budget trial). No
decision rule applied; not logged against the variant budget.

Data: `data/skew/skew_daily_2020_2025.csv` (Yahoo Finance ^SKEW, boundary-
checked against the reported 161.86 close on 2025-12-15 -- exact match).
MNQ 1-minute continuous front-month OHLCV, already owned and audited.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month

SKEW_PATH = "data/skew/skew_daily_2020_2025.csv"
HORIZONS = {"5d": 5, "20d": 20, "60d": 60}


def main():
    print("Loading SKEW daily closes (2020-2023, matching this project's standard development block)...")
    skew = pd.read_csv(SKEW_PATH)
    skew["date"] = pd.to_datetime(skew["date"], utc=True)
    skew["date_only"] = skew["date"].dt.date
    skew = skew[(skew["date"] >= "2020-01-01") & (skew["date"] <= "2023-12-31")]
    print(f"  {len(skew)} SKEW observations")

    print("\nBuilding MNQ daily closes from 1-minute continuous front-month OHLCV...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date
    print(f"  {len(daily)} MNQ daily bars")

    merged = pd.merge(daily[["date_only", "close"]], skew[["date_only", "skew_close"]], on="date_only", how="inner")
    merged = merged.sort_values("date_only").reset_index(drop=True)
    print(f"  {len(merged)} matched trading days")

    close_arr = merged["close"].to_numpy()
    skew_arr = merged["skew_close"].to_numpy()

    print("\nComputing causal trailing-252-day SKEW percentile rank...")
    percentile = np.full(len(skew_arr), np.nan)
    for i in range(252, len(skew_arr)):
        window = skew_arr[i - 252:i + 1]
        percentile[i] = stats.percentileofscore(window, skew_arr[i])
    merged["skew_pctile"] = percentile

    for label, h in HORIZONS.items():
        merged[f"fwd_ret_{label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    valid = merged.dropna(subset=["skew_pctile"]).copy()
    print(f"  {len(valid)} days with a valid trailing-252-day SKEW percentile (post warm-up)")

    print("\n=== Check 1: does elevated SKEW (top decile, tail-hedge demand) predict BELOW-average "
          "forward MNQ returns, and does depressed SKEW predict ABOVE-average returns? "
          "(the claim's own predicted direction) ===")
    high_skew = valid[valid["skew_pctile"] >= 90]
    low_skew = valid[valid["skew_pctile"] <= 10]
    print(f"  High-SKEW days (>=90th pctile, trailing 252d): n={len(high_skew)}")
    print(f"  Low-SKEW days (<=10th pctile, trailing 252d): n={len(low_skew)}")

    for label in HORIZONS:
        col = f"fwd_ret_{label}"
        overall_mean = valid[col].mean()
        high_mean = high_skew[col].mean()
        low_mean = low_skew[col].mean()
        t_high, p_high = stats.ttest_1samp(high_skew[col].dropna(), overall_mean) if high_skew[col].notna().sum() > 1 else (np.nan, np.nan)
        t_low, p_low = stats.ttest_1samp(low_skew[col].dropna(), overall_mean) if low_skew[col].notna().sum() > 1 else (np.nan, np.nan)
        print(f"  {label}: overall mean={overall_mean:+.2f}pts | "
              f"high-SKEW mean={high_mean:+.2f}pts (vs overall, t={t_high:.2f} p={p_high:.3f}) | "
              f"low-SKEW mean={low_mean:+.2f}pts (vs overall, t={t_low:.2f} p={p_low:.3f})")

    print("\n=== Check 2: full-range correlation between SKEW percentile and forward returns "
          "(not just the extremes) ===")
    for label in HORIZONS:
        col = f"fwd_ret_{label}"
        sub = valid.dropna(subset=[col])
        r, p = stats.pearsonr(sub["skew_pctile"], sub[col])
        print(f"  {label}: n={len(sub)}, Pearson r(SKEW pctile, fwd return)={r:+.4f}, p={p:.4f} "
              f"({'NEGATIVE, consistent with the tail-risk-warning claim' if r < 0 else 'POSITIVE, inconsistent with the claim'})")

    print("\n=== Check 3: regime breakdown -- is any effect concentrated in a single year? ===")
    valid["year"] = pd.to_datetime(valid["date_only"]).dt.year
    for yr in [2020, 2021, 2022, 2023]:
        sub = valid[valid["year"] == yr]
        if len(sub) < 30:
            continue
        col = "fwd_ret_20d"
        sub2 = sub.dropna(subset=[col])
        if len(sub2) < 10:
            continue
        r, p = stats.pearsonr(sub2["skew_pctile"], sub2[col])
        print(f"  {yr}: n={len(sub2)}, 20d corr(SKEW pctile, fwd return)=r={r:+.4f} p={p:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
