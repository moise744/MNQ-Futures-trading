"""Corrected, causal re-test of the 52-week-high nearness candidate.

`fifty_two_week_high_evidence_gathering.py` found a striking Simpson's-
paradox pattern: the pooled correlation between nearness and forward
20-day return was null, but EVERY individual year showed a strong,
consistent, highly significant NEGATIVE relationship (r=-0.29 to -0.70,
all p<0.0001). Demeaning by calendar year isolated this within-year
relationship cleanly: r=-0.398, p<0.0001.

BUT demeaning by calendar year is not something a real-time trader could
compute -- it requires knowing that year's full-year average nearness and
average forward return, including days that haven't happened yet. This is
a genuine look-ahead problem in the verification itself, caught before
being reported as a tradeable finding (the same discipline already
applied to H_R, CS-spread, and the OpEx directional check this session).

Fix: replace calendar-year demeaning with a CAUSAL, trailing-window
detrend -- today's nearness and forward return are compared against their
own TRAILING (already-observed) rolling average, not a future-dependent
year average. This tests whether the same underlying relationship
survives a real-time-computable construction.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

DETREND_WINDOW = 120  # trailing trading days, causal


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023), resampling to daily...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()

    daily["rolling_252d_high"] = daily["close"].rolling(252, min_periods=252).max().shift(1)
    daily["nearness"] = (daily["close"] / daily["rolling_252d_high"]).shift(1)
    daily = daily.dropna(subset=["nearness"])

    closes = daily["close"].to_numpy()
    daily["fwd_ret_20d"] = np.r_[closes[20:] - closes[:-20], [np.nan] * 20]

    print(f"Causal detrend: today's nearness/fwd-return relative to their own trailing "
          f"{DETREND_WINDOW}-day rolling average (fully computable in real time)...")
    daily["nearness_trailing_avg"] = daily["nearness"].rolling(DETREND_WINDOW, min_periods=DETREND_WINDOW).mean().shift(1)
    daily["nearness_detrended"] = daily["nearness"] - daily["nearness_trailing_avg"]

    d = daily.dropna(subset=["fwd_ret_20d", "nearness_detrended"]).copy()
    print(f"  {len(d)} days with valid causal-detrended data\n")

    res = block_bootstrap_correlation(d["nearness_detrended"].tolist(), d["fwd_ret_20d"].tolist(),
                                       block_size=20, n_bootstrap=5000, seed=0)
    print(f"Causal-detrended correlation (nearness relative to its own trailing {DETREND_WINDOW}d average "
          f"vs. raw fwd 20d return): n={res.n_observations}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\n=== Regime breakdown by year (causal-detrended version) ===")
    d["year"] = d.index.year
    for yr in sorted(d["year"].unique()):
        sub = d[d["year"] == yr]
        if len(sub) < 20:
            continue
        r, p = stats.pearsonr(sub["nearness_detrended"], sub["fwd_ret_20d"])
        print(f"  {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f} (naive, quick regime scan only)")

    print("\n=== Extreme subset: most-above-own-trailing-average nearness (top decile) -- "
          "should show the strongest (negative, per the within-year finding) effect if real ===")
    q90 = d["nearness_detrended"].quantile(0.90)
    extreme = d[d["nearness_detrended"] >= q90]
    res_extreme = block_bootstrap_mean(extreme["fwd_ret_20d"].tolist(), block_size=20, n_bootstrap=5000, seed=0)
    baseline = d["fwd_ret_20d"].mean()
    print(f"  n={len(extreme)}, mean fwd 20d ret={res_extreme.point_estimate:+.2f} (baseline={baseline:+.2f}), "
          f"p={res_extreme.p_value:.4f}")


if __name__ == "__main__":
    main()
