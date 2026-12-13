"""Discovery-phase evidence-gathering for the VIX-level regime-conditioning candidate
(mechanism: Giot 2005 and related literature -- elevated VIX levels tend to precede
above-average subsequent equity returns; depressed VIX levels tend to precede below-average
returns; forced-selling-exhaustion / complacency-correction mechanism). Distinct from the
already-tested-and-rejected VIX-futures-roll-yield candidate (which is about harvesting term-
structure premium from being short VIX itself -- ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md
Section 4.6), and distinct from Hypothesis M (MNQ's own single-session price-based
capitulation trigger, not an external broad-market volatility gauge).

NOT a pre-registered hypothesis test. Matches this project's own established two-stage
precedent for Hypothesis M and the COT contrarian-flow candidate (evidence-gathering BEFORE
committing to a fixed signal definition and a variant-budget trial). No decision rule is
applied here; nothing here is logged against the variant budget.

Data: `data/vix/vix_daily_2020_2023.csv` (Yahoo Finance ^VIX, verified against the documented
2020-03-16 all-time closing high of 82.69 before use). MNQ 1-minute continuous front-month
OHLCV, already owned and audited.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month

VIX_PATH = "data/vix/vix_daily_2020_2023.csv"
HORIZONS = {"5d": 5, "20d": 20, "60d": 60}


def main():
    print("Loading VIX daily closes (2020-2023)...")
    vix = pd.read_csv(VIX_PATH)
    vix["date"] = pd.to_datetime(vix["date"], utc=True)
    vix["date_only"] = vix["date"].dt.date
    print(f"  {len(vix)} VIX observations")

    print("\nBuilding MNQ daily closes from 1-minute continuous front-month OHLCV...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date
    print(f"  {len(daily)} MNQ daily bars")

    merged = pd.merge(daily[["date_only", "close"]], vix[["date_only", "vix_close"]], on="date_only", how="inner")
    merged = merged.sort_values("date_only").reset_index(drop=True)
    print(f"  {len(merged)} matched trading days")

    close_arr = merged["close"].to_numpy()
    vix_arr = merged["vix_close"].to_numpy()

    # VIX percentile rank computed causally: at each day t, rank vix[t] against ONLY the
    # trailing 252 (1 trading year) VIX observations up to and including t, so the "extreme"
    # classification never uses future information.
    print("\nComputing causal trailing-252-day VIX percentile rank...")
    percentile = np.full(len(vix_arr), np.nan)
    for i in range(252, len(vix_arr)):
        window = vix_arr[i - 252:i + 1]
        percentile[i] = stats.percentileofscore(window, vix_arr[i])
    merged["vix_pctile"] = percentile

    for label, h in HORIZONS.items():
        merged[f"fwd_ret_{label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    valid = merged.dropna(subset=["vix_pctile"]).copy()
    print(f"  {len(valid)} days with a valid trailing-252-day VIX percentile (post warm-up)")

    print("\n=== Check 1: does elevated VIX (top decile, >=90th pctile) predict ABOVE-average "
          "forward MNQ returns, and does depressed VIX (bottom decile, <=10th pctile) predict "
          "BELOW-average forward returns? (Giot 2005's own claim direction) ===")
    high_vix = valid[valid["vix_pctile"] >= 90]
    low_vix = valid[valid["vix_pctile"] <= 10]
    print(f"  High-VIX days (>=90th pctile, trailing 252d): n={len(high_vix)}")
    print(f"  Low-VIX days (<=10th pctile, trailing 252d): n={len(low_vix)}")

    for label in HORIZONS:
        col = f"fwd_ret_{label}"
        overall_mean = valid[col].mean()
        high_mean = high_vix[col].mean()
        low_mean = low_vix[col].mean()
        t_high, p_high = stats.ttest_1samp(high_vix[col].dropna(), overall_mean) if high_vix[col].notna().sum() > 1 else (np.nan, np.nan)
        t_low, p_low = stats.ttest_1samp(low_vix[col].dropna(), overall_mean) if low_vix[col].notna().sum() > 1 else (np.nan, np.nan)
        print(f"  {label}: overall mean={overall_mean:+.2f}pts | "
              f"high-VIX mean={high_mean:+.2f}pts (vs overall, t={t_high:.2f} p={p_high:.3f}) | "
              f"low-VIX mean={low_mean:+.2f}pts (vs overall, t={t_low:.2f} p={p_low:.3f})")

    print("\n=== Check 2: full-range correlation between VIX percentile and forward returns "
          "(not just the extremes) ===")
    for label in HORIZONS:
        col = f"fwd_ret_{label}"
        sub = valid.dropna(subset=[col])
        r, p = stats.pearsonr(sub["vix_pctile"], sub[col])
        print(f"  {label}: n={len(sub)}, Pearson r(VIX pctile, fwd return)={r:+.4f}, p={p:.4f} "
              f"({'POSITIVE, consistent with Giot' if r > 0 else 'NEGATIVE, inconsistent with Giot'})")

    print("\n=== Check 3: regime breakdown -- is any effect concentrated in the 2020 COVID year? ===")
    valid["year"] = pd.to_datetime(valid["date_only"]).dt.year
    for yr in [2020, 2021, 2022, 2023]:
        sub = valid[valid["year"] == yr]
        if len(sub) < 30:
            continue
        col = "fwd_ret_20d"
        sub2 = sub.dropna(subset=[col])
        if len(sub2) < 10:
            continue
        r, p = stats.pearsonr(sub2["vix_pctile"], sub2[col])
        print(f"  {yr}: n={len(sub2)}, 20d corr(VIX pctile, fwd return)=r={r:+.4f} p={p:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
