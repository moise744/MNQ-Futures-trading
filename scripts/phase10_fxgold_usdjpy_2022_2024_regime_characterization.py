"""FX & XAU/USD track, USD/JPY Phase 10 -- characterizing the 2022-2024
validation block's own statistical properties against the historical
distribution of comparable 3-year windows.

Budget-free diagnostic, NOT logged against the variant budget -- matches
this track's own established precedent (the A/D CPCV diagnostic,
`scripts/phase10_fxgold_usdjpy_ad_cpcv_validation_block.py`) and the MNQ
track's own precedent (e.g. `DISCOVERY_2022_REGIME_CHARACTERIZATION.md`).

Motivated by Hypotheses A, D, and E all showing an identical "development
block fails, 2022-2024 validation block shows a significant/near-significant
effect" pattern across THREE mechanistically unrelated predictors (a bond
yield, an oil price, and a pure calendar classification). If 2022-2024 is
simply an unusually volatile/trending/differently-distributed 3-year window
relative to history, that alone could explain why many unrelated statistical
tests show apparent "significance" there regardless of true predictive
content -- this diagnostic checks that directly by comparing 2022-2024's own
realized statistics against a historical distribution of overlapping 3-year
windows.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.fx_corpus import load_range, resample

SYMBOL = "usdjpy"
FULL_START, FULL_END = "2008-01-01", "2024-12-31"
TARGET_START, TARGET_END = "2022-01-01", "2024-12-31"
WINDOW_TRADING_DAYS = 756  # approx 3 trading years (252 * 3)
STEP_DAYS = 21  # approx monthly step between overlapping windows


def build_daily_returns() -> pd.DataFrame:
    minute = load_range(SYMBOL, FULL_START, FULL_END)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.date
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["close"])
    close_arr = daily["close"].to_numpy()
    log_close = np.log(close_arr)
    daily["daily_ret"] = np.r_[[np.nan], log_close[1:] - log_close[:-1]]
    return daily.dropna(subset=["daily_ret"]).reset_index(drop=True)


def window_stats(rets: np.ndarray) -> dict:
    return {
        "n": len(rets),
        "mean": float(np.mean(rets)),
        "annualized_return_pct": float(np.sum(rets)) * 100,
        "std": float(np.std(rets, ddof=1)),
        "annualized_vol_pct": float(np.std(rets, ddof=1) * np.sqrt(252)) * 100,
        "skew": float(pd.Series(rets).skew()),
        "kurtosis": float(pd.Series(rets).kurtosis()),
        "lag1_autocorr": float(pd.Series(rets).autocorr(lag=1)),
        "max_drawup_pct": float(np.max(np.cumsum(rets))) * 100,
        "max_drawdown_pct": float(np.min(np.cumsum(rets))) * 100,
    }


def main():
    print("Loading USD/JPY daily returns 2008-2024 for 3-year rolling-window regime characterization...")
    daily = build_daily_returns()
    rets = daily["daily_ret"].to_numpy()
    dates = daily["date_only"].to_numpy()
    n = len(rets)
    print(f"  {n} total trading days, {dates[0]} to {dates[-1]}")

    # Target window: the actual 2022-2024 validation block
    target_mask = (daily["date_only"] >= pd.to_datetime(TARGET_START).date()) & \
                  (daily["date_only"] <= pd.to_datetime(TARGET_END).date())
    target_rets = daily.loc[target_mask, "daily_ret"].to_numpy()
    target_stats = window_stats(target_rets)

    print("\n" + "=" * 78)
    print("TARGET WINDOW: 2022-01-01 to 2024-12-31 (the actual validation block)")
    print("=" * 78)
    for k, v in target_stats.items():
        print(f"  {k}: {v:.4f}" if isinstance(v, float) else f"  {k}: {v}")

    # Historical distribution: all overlapping WINDOW_TRADING_DAYS-day windows
    # stepped every STEP_DAYS days across the full 2008-2024 sample (includes
    # the target window itself, deliberately, as a check-baseline -- 2022-2024
    # is a real 3-year sub-period of this same history, not an ambiguous
    # decision).
    window_results = []
    starts = list(range(0, n - WINDOW_TRADING_DAYS, STEP_DAYS))
    for s in starts:
        w = rets[s : s + WINDOW_TRADING_DAYS]
        window_results.append(window_stats(w))
    hist_df = pd.DataFrame(window_results)

    print("\n" + "=" * 78)
    print(f"HISTORICAL DISTRIBUTION: {len(hist_df)} overlapping {WINDOW_TRADING_DAYS}-trading-day windows, "
          f"stepped every {STEP_DAYS} days across 2008-2024")
    print("=" * 78)

    for metric in ["annualized_return_pct", "annualized_vol_pct", "skew", "kurtosis", "lag1_autocorr",
                   "max_drawup_pct", "max_drawdown_pct"]:
        target_val = target_stats[metric]
        pctile = float((hist_df[metric] < target_val).mean() * 100)
        print(f"  {metric}: target={target_val:+.4f}, historical mean={hist_df[metric].mean():+.4f}, "
              f"historical std={hist_df[metric].std():.4f}, target percentile={pctile:.1f}%")

    print("\n" + "=" * 78)
    print("INTERPRETATION")
    print("=" * 78)
    vol_pctile = float((hist_df["annualized_vol_pct"] < target_stats["annualized_vol_pct"]).mean() * 100)
    trend_pctile = float((hist_df["annualized_return_pct"].abs() < abs(target_stats["annualized_return_pct"])).mean() * 100)
    print(f"  2022-2024 annualized volatility percentile (vs. all overlapping 3yr windows 2008-2024): "
          f"{vol_pctile:.1f}%")
    print(f"  2022-2024 |trend magnitude| percentile: {trend_pctile:.1f}%")
    if vol_pctile > 90 or trend_pctile > 90:
        print("  => 2022-2024 IS a statistical outlier on volatility and/or trend magnitude relative to "
              "history, consistent with the 'macro-anomalous window' explanation for the dev-fail/"
              "validation-pass pattern.")
    else:
        print("  => 2022-2024 is NOT an extreme outlier on volatility/trend relative to history -- the "
              "'macro-anomalous window' explanation is weaker than it appeared; some other explanation "
              "(e.g. genuine but weak/regime-specific predictive content) deserves more consideration.")


if __name__ == "__main__":
    main()
