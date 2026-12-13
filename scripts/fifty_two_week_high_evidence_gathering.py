"""Discovery-phase evidence-gathering: 52-week-high proximity momentum --
found via a genuine academic literature search this session (George &
Hwang 2004, "The 52-Week High and Momentum Investing," Journal of Finance
-- a top-tier, peer-reviewed source, materially stronger than most rank-6
practitioner sources tested this session). Confirmed via grep to be
completely untested in this project.

Genuinely distinct from every prior momentum candidate (Hypotheses A, E,
K, N all used PAST-RETURN-based signals -- N-day price change, directional
run length, entropy-conditioned reversion). This uses an ANCHORING-based
signal instead: nearness of the current price to its own trailing 52-week
high, a behavioral reference point distinct from recent returns. The
paper's own headline finding: proximity to the 52-week high DOMINATES the
forecasting power of past returns for future returns -- i.e., two
instruments with identical recent returns can have very different forward
expectations depending on how close each is to its own 52-week high.

Mechanism (anchoring bias, per the source paper): investors use the
52-week high as a reference point and are reluctant to immediately bid
prices above it even when new information warrants it (for stocks near
their high) -- causing gradual, multi-period underreaction/continuation
once the price does break through, rather than instantaneous adjustment.
Named loser: participants anchored to the 52-week high as a psychological
ceiling, who underreact to genuinely positive information once price
approaches or breaks that level, creating a slow-adjustment drift that
momentum-aware traders can capture.

Data: MNQ's own already-owned 1-minute OHLCV, resampled daily. Zero new
data cost. Not a pre-registered hypothesis test. Block-bootstrap
significance throughout. No decision rule. Not logged against the
variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean, block_bootstrap_correlation

LOOKBACK = 252  # trading days, ~52 weeks
HORIZONS = {"5d": 5, "20d": 20, "60d": 60}


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023), resampling to daily...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()

    daily["rolling_252d_high"] = daily["close"].rolling(LOOKBACK, min_periods=LOOKBACK).max().shift(1)
    daily["nearness"] = (daily["close"] / daily["rolling_252d_high"]).shift(1)  # causal: yesterday's nearness
    daily = daily.dropna(subset=["nearness"])
    print(f"  {len(daily)} days with a valid, causal 52-week-high nearness measure\n")
    print(f"Nearness distribution:\n{daily['nearness'].describe().round(4).to_string()}")

    closes = daily["close"].to_numpy()
    for label, h in HORIZONS.items():
        daily[f"fwd_ret_{label}"] = np.r_[closes[h:] - closes[:-h], [np.nan] * h]

    print("\n=== Check 1: does nearness to the 52-week high predict forward returns "
          "(positive correlation = higher nearness -> more forward continuation)? ===")
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = daily.dropna(subset=[col, "nearness"])
        res = block_bootstrap_correlation(sub["nearness"].tolist(), sub[col].tolist(), block_size=h,
                                           n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\n=== Check 2 (the paper's own headline test): high-nearness (top tercile) vs. low-nearness "
          "(bottom tercile) mean forward return, 20d horizon ===")
    q33, q67 = daily["nearness"].quantile([1/3, 2/3])
    high_near = daily[daily["nearness"] >= q67].dropna(subset=["fwd_ret_20d"])
    low_near = daily[daily["nearness"] <= q33].dropna(subset=["fwd_ret_20d"])
    res_high = block_bootstrap_mean(high_near["fwd_ret_20d"].tolist(), block_size=20, n_bootstrap=5000, seed=0)
    res_low = block_bootstrap_mean(low_near["fwd_ret_20d"].tolist(), block_size=20, n_bootstrap=5000, seed=0)
    print(f"  High-nearness (top tercile): n={len(high_near)}, mean={res_high.point_estimate:+.2f}, "
          f"p={res_high.p_value:.4f}")
    print(f"  Low-nearness (bottom tercile): n={len(low_near)}, mean={res_low.point_estimate:+.2f}, "
          f"p={res_low.p_value:.4f}")

    print("\n=== Check 3: extreme nearness only (top decile, essentially AT the 52-week high) -- "
          "should show the STRONGEST continuation if the mechanism is real ===")
    q90 = daily["nearness"].quantile(0.90)
    extreme = daily[daily["nearness"] >= q90].dropna(subset=["fwd_ret_20d"])
    res_extreme = block_bootstrap_mean(extreme["fwd_ret_20d"].tolist(), block_size=20, n_bootstrap=5000, seed=0)
    print(f"  n={len(extreme)}, mean={res_extreme.point_estimate:+.2f}, p={res_extreme.p_value:.4f}")

    print("\n=== Check 4: regime breakdown by year, 20d horizon (nearness level correlation) ===")
    daily2 = daily.dropna(subset=["fwd_ret_20d", "nearness"]).copy()
    daily2["year"] = daily2.index.year
    for yr in sorted(daily2["year"].unique()):
        sub = daily2[daily2["year"] == yr]
        if len(sub) < 20:
            continue
        r, p = stats.pearsonr(sub["nearness"], sub["fwd_ret_20d"])
        print(f"  {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f} (naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
