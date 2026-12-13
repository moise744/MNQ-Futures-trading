"""Discovery-phase evidence-gathering: realized-volatility term structure
(ratio of short-term to long-term realized volatility) as a stress/
dislocation-and-reversion signal for MNQ. Genuinely new to this project
(confirmed via grep) and, unlike most of this session's Template A
candidates, uses ONLY MNQ's own already-owned price data -- no external
fetch, sidestepping every data-access issue encountered elsewhere this
session (CBOE blocks, etc.).

Mechanism (0.6): volatility is well-documented as mean-reverting/regime-
switching (GARCH clustering, the same literature that grounded the
Bollinger squeeze candidate). When short-term realized volatility (5d)
spikes well above the longer-term baseline (60d) -- ratio > 1 -- that
signals an acute stress/dislocation episode. Two competing, both
plausible, hypotheses tested honestly rather than assumed: (a) the
dislocation itself REVERTS (contrarian bounce, price mean-reverts once
acute stress passes), or (b) the stress signals genuine regime change and
CONTINUES (momentum/crisis persistence). Named loser: participants caught
on the wrong side of whichever pattern actually dominates.

Data: MNQ 1-minute OHLCV (resampled to daily), 2020-2023 development
block -- entirely internal, no new data source. Not a pre-registered
hypothesis test. Block-bootstrap significance throughout. No decision
rule. Not logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

SHORT_WINDOW = 5
LONG_WINDOW = 60
HORIZONS = {"5d": 5, "10d": 10, "20d": 20}
N_BOOTSTRAP = 5000


def main():
    print("Loading MNQ daily bars, 2020-2023...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    print(f"  {len(daily)} daily bars")

    ret = daily["close"].pct_change()
    short_vol = ret.rolling(SHORT_WINDOW).std()
    long_vol = ret.rolling(LONG_WINDOW).std()
    daily["vol_ratio"] = short_vol / long_vol
    print(f"  Vol ratio distribution: mean={daily['vol_ratio'].mean():.2f}, "
          f"median={daily['vol_ratio'].median():.2f}, 90th pctile={daily['vol_ratio'].quantile(0.9):.2f}")

    close_arr = daily["close"].to_numpy()
    for label, h in HORIZONS.items():
        daily[f"fwd_ret_{label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    print("\n=== Check 1: does vol_ratio LEVEL predict forward return direction (pooled, not decile-split)? ===")
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = daily.dropna(subset=[col, "vol_ratio"])
        res = block_bootstrap_correlation(sub["vol_ratio"].tolist(), sub[col].tolist(), block_size=h,
                                           n_bootstrap=N_BOOTSTRAP, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\n=== Check 2: extreme stress days only (top decile of vol_ratio), forward return -- tests "
          "the contrarian-bounce claim directly ===")
    threshold = daily["vol_ratio"].quantile(0.90)
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        extreme = daily[daily["vol_ratio"] >= threshold].dropna(subset=[col])
        baseline = daily.dropna(subset=[col])[col].mean()
        res = block_bootstrap_mean(extreme[col].tolist(), block_size=h, n_bootstrap=N_BOOTSTRAP, seed=0)
        print(f"  {label}: n={len(extreme)}, mean={res.point_estimate:+.2f} (baseline={baseline:+.2f}), "
              f"p={res.p_value:.4f}")

    print("\n=== Check 3: does the SIGN of the recent move matter (stress-down vs. stress-up), 10d forward? "
          "-- tests whether reversion/continuation differs by direction of the dislocation ===")
    daily["recent_ret_5d"] = daily["close"].diff(SHORT_WINDOW)
    extreme_10 = daily[daily["vol_ratio"] >= threshold].dropna(subset=["fwd_ret_10d", "recent_ret_5d"])
    stress_down = extreme_10[extreme_10["recent_ret_5d"] < 0]
    stress_up = extreme_10[extreme_10["recent_ret_5d"] > 0]
    res_down = block_bootstrap_mean(stress_down["fwd_ret_10d"].tolist(), block_size=10, n_bootstrap=N_BOOTSTRAP, seed=0)
    res_up = block_bootstrap_mean(stress_up["fwd_ret_10d"].tolist(), block_size=10, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  Stress-DOWN (n={len(stress_down)}): mean={res_down.point_estimate:+.2f}pt, p={res_down.p_value:.4f}")
    print(f"  Stress-UP   (n={len(stress_up)}): mean={res_up.point_estimate:+.2f}pt, p={res_up.p_value:.4f}")

    print("\n=== Check 4: regime breakdown by year, 10d horizon, extreme-stress subset ===")
    extreme_y = daily[daily["vol_ratio"] >= threshold].dropna(subset=["fwd_ret_10d"]).copy()
    extreme_y["year"] = extreme_y.index.year
    for yr, sub in extreme_y.groupby("year"):
        if len(sub) < 10:
            continue
        t, p = stats.ttest_1samp(sub["fwd_ret_10d"], 0)
        print(f"  {yr}: n={len(sub)}, naive mean={sub['fwd_ret_10d'].mean():+.2f}, naive p={p:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
