"""Free (no variant-budget cost) Discovery-phase screen -- FRACTIONAL
DIFFERENTIATION (AFML Chapter 5), the THIRD and final AFML technique
flagged in this project's own reading notes as read-but-never-
empirically-applied to real MNQ data. Directly per the owner's own "be
dynamic in all angles" direction.

The standard AFML procedure, reused via the already-implemented, already-
tested `engine.features.frac_diff.frac_diff_ffd` module (built earlier
in this project's history, never yet used in an actual Phase 5+ test):
raw log prices (d=0) preserve all memory but are non-stationary (most
statistical tests, including ML models trained on levels, assume/require
stationarity); simple returns (d=1) achieve stationarity but destroy
almost all memory/information about the price LEVEL. Fractional
differentiation finds the MINIMUM d in (0,1) that achieves stationarity
(via an Augmented Dickey-Fuller test) while preserving as much memory as
possible -- a genuinely different feature construction from every
"trend_Nd"-style simple-return feature already tried in ml3/ml4/ml5.

This is a raw-edge/Discovery-phase test of the resulting series' own
correlation with forward returns (RESEARCH_RULES.md 0.2's own sequencing: test
the raw signal before any classifier/meta-labeling machinery), not
another ML prediction model -- the genuinely new question is simply
"does a fractionally-differenced price level carry forward-return
information that raw levels (too much memory, non-stationary) and
simple returns (too little memory) each individually miss."
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.tsa.stattools import adfuller

from engine.features.frac_diff import frac_diff_ffd
from scripts.inside_day_breakout_direction_evidence_gathering import build_daily_ohlc
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars


def find_minimum_d(log_close: pd.Series, d_grid=None, adf_crit=-2.8623) -> pd.DataFrame:
    """Standard AFML procedure: for each candidate d, frac-diff the series,
    run ADF, record the test statistic and the resulting series' own
    correlation with the ORIGINAL log-price level. adf_crit is the 95%
    critical value for the ADF test with a constant (AFML's own Table 5.2,
    N>500)."""
    if d_grid is None:
        d_grid = np.arange(0.0, 1.05, 0.1)
    rows = []
    for d in d_grid:
        fd = frac_diff_ffd(log_close, d)
        fd_valid = fd.dropna()
        if len(fd_valid) < 50:
            continue
        adf_stat = adfuller(fd_valid, maxlag=1, regression="c", autolag=None)[0]
        corr = fd_valid.corr(log_close.reindex(fd_valid.index))
        rows.append({"d": round(d, 2), "adf_stat": adf_stat, "corr_with_level": corr,
                     "n_valid": len(fd_valid), "stationary_at_95pct": adf_stat < adf_crit})
    return pd.DataFrame(rows)


def main():
    print("Loading MNQ RTH bars, full available range 2020-2024, aggregating to daily...")
    rth = build_rth_bars(date(2020, 1, 1), date(2024, 12, 31))
    daily = build_daily_ohlc(rth).set_index("trading_date")
    daily.index = pd.to_datetime(daily.index)
    log_close = np.log(daily["close"])
    print(f"  {len(daily)} daily bars")

    print("\nSearching for the minimum fractional-differencing order d that achieves stationarity "
          "(AFML Ch.5's own standard procedure)...")
    d_search = find_minimum_d(log_close)
    print(d_search.to_string(index=False))

    stationary_rows = d_search[d_search["stationary_at_95pct"]]
    if len(stationary_rows) == 0:
        print("\nNo d in the tested grid achieved stationarity at 95% -- aborting.")
        return
    optimal_d = float(stationary_rows.iloc[0]["d"])
    print(f"\nMinimum d achieving stationarity: {optimal_d} "
          f"(correlation with original log-price level: {stationary_rows.iloc[0]['corr_with_level']:.4f})")

    fd_series = frac_diff_ffd(log_close, optimal_d)

    # Raw-edge test: does the frac-diff'd level (known at day t's own close) predict day t+1's forward return?
    fwd_ret = log_close.shift(-1) - log_close
    panel = pd.DataFrame({"fd": fd_series, "fwd_ret": fwd_ret}).dropna()
    print(f"\n{'='*70}\nRAW-EDGE TEST: frac-diff'd level (d={optimal_d}) vs. next-day forward return\n{'='*70}")
    r, p = stats.pearsonr(panel["fd"], panel["fwd_ret"])
    print(f"n={len(panel)} Pearson r={r:+.4f} p={p:.4f}")

    # Compare against the two extremes this construction sits between: the raw (non-stationary) log-price
    # level itself, and the simple d=1 daily return -- to see whether the "just enough" middle ground
    # actually captures something either extreme misses.
    panel_raw = pd.DataFrame({"level": log_close, "fwd_ret": fwd_ret}).dropna()
    r_raw, p_raw = stats.pearsonr(panel_raw["level"], panel_raw["fwd_ret"])
    print(f"\nFor comparison -- raw (non-stationary) log-price level vs. next-day return: "
          f"n={len(panel_raw)} r={r_raw:+.4f} p={p_raw:.4f}")

    simple_ret = log_close.diff()
    panel_ret = pd.DataFrame({"ret": simple_ret, "fwd_ret": fwd_ret}).dropna()
    r_ret, p_ret = stats.pearsonr(panel_ret["ret"], panel_ret["fwd_ret"])
    print(f"For comparison -- simple (d=1) daily return vs. next-day return (raw AR(1)): "
          f"n={len(panel_ret)} r={r_ret:+.4f} p={p_ret:.4f}")

    print("\nYear-by-year (frac-diff'd level vs. next-day return):")
    panel["year"] = panel.index.year
    for yr, grp in panel.groupby("year"):
        if len(grp) < 20:
            continue
        r_y, p_y = stats.pearsonr(grp["fd"], grp["fwd_ret"])
        print(f"  {yr}: n={len(grp)} r={r_y:+.4f} p={p_y:.4f}")


if __name__ == "__main__":
    main()
