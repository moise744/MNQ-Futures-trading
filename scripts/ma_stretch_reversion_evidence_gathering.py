"""Discovery-phase evidence-gathering: moving-average-deviation ("stretch")
mean reversion -- an explicitly flagged, never-tested candidate from this
project's own book-mining notes (`PHASE1_CHEATCODES_NOTES.md` Q_CC5.1,
Kevin Davey's "Algo Trading Cheat Codes," rank-6 hypothesis-generator
source, not evidence). Confirmed distinct from Hypothesis E (which used
an N-day directional RUN LENGTH, not distance from a moving average) and
from every other candidate tested this session.

Mechanism: price unusually far from its own recent rolling average
reflects an overextension not yet corrected by two-sided trading --
whoever pushed price that far without a sustained shift in view gets
faded once the extension normalizes. Named loser: momentum/trend
extrapolators who chase price further away from its recent average
without recognizing statistical overextension.

MA length not specified in the source (not preserved in this project's
own extraction notes) -- chosen independently as a standard, non-fitted
20-trading-day value, per this project's own "not guessed at, not
cherry-picked" discipline. Stretch normalized by ATR (already-built
Wilder ATR, reused from H_S's own stop-engineering work) so the
"unusual" threshold is meaningful across volatility regimes, not just a
raw point distance.

Data: MNQ's own already-owned 1-minute OHLCV, resampled to daily bars
(matching the source's own daily framing). Zero new data cost. Not a
pre-registered hypothesis test. Block-bootstrap significance throughout.
No decision rule. Not logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

MA_LENGTH = 20
ATR_LENGTH = 14
HORIZONS = {"1d": 1, "5d": 5, "20d": 20}


def wilder_atr(high, low, close, period):
    n = len(close)
    tr = np.full(n, np.nan)
    tr[0] = high[0] - low[0]
    for i in range(1, n):
        tr[i] = max(high[i] - low[i], abs(high[i] - close[i - 1]), abs(low[i] - close[i - 1]))
    atr = np.full(n, np.nan)
    if n > period:
        atr[period - 1] = tr[:period].mean()
        for i in range(period, n):
            atr[i] = (atr[i - 1] * (period - 1) + tr[i]) / period
    return atr


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023), resampling to daily...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna()

    daily["ma"] = daily["close"].rolling(MA_LENGTH).mean()
    highs, lows, closes = daily["high"].to_numpy(), daily["low"].to_numpy(), daily["close"].to_numpy()
    atr = wilder_atr(highs, lows, closes, ATR_LENGTH)
    daily["atr"] = atr

    # Causal: use YESTERDAY's MA/ATR/close-vs-MA distance to decide TODAY's entry (avoid same-bar lookahead).
    daily["stretch_atr_units"] = ((daily["close"] - daily["ma"]) / daily["atr"]).shift(1)
    daily = daily.dropna(subset=["stretch_atr_units"])
    print(f"  {len(daily)} days with a valid stretch measure\n")
    print(f"Stretch (ATR units) distribution:\n{daily['stretch_atr_units'].describe().round(3).to_string()}")

    closes_arr = daily["close"].to_numpy()
    for label, h in HORIZONS.items():
        daily[f"fwd_ret_{label}"] = np.r_[closes_arr[h:] - closes_arr[:-h], [np.nan] * h]

    q10, q90 = daily["stretch_atr_units"].quantile([0.10, 0.90])
    stretched_low = daily[daily["stretch_atr_units"] <= q10]   # far BELOW MA -> expect reversion UP
    stretched_high = daily[daily["stretch_atr_units"] >= q90]  # far ABOVE MA -> expect reversion DOWN

    print(f"\nStretched-low threshold (10th pct): {q10:.3f} ATR units; stretched-high (90th pct): {q90:.3f}")

    print("\n=== Check 1: does price far BELOW its MA (bottom decile) revert UP? "
          "(fwd return should be POSITIVE if the mechanism is real) ===")
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = stretched_low.dropna(subset=[col])
        res = block_bootstrap_mean(sub[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, mean={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")

    print("\n=== Check 2: does price far ABOVE its MA (top decile) revert DOWN? "
          "(fwd return should be NEGATIVE if the mechanism is real) ===")
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = stretched_high.dropna(subset=[col])
        res = block_bootstrap_mean(sub[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, mean={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")

    print("\n=== Check 3: most extreme stretch only (bottom/top 3%) -- should show the STRONGEST "
          "reversion if the mechanism is real ===")
    q03, q97 = daily["stretch_atr_units"].quantile([0.03, 0.97])
    extreme_low = daily[daily["stretch_atr_units"] <= q03].dropna(subset=["fwd_ret_5d"])
    extreme_high = daily[daily["stretch_atr_units"] >= q97].dropna(subset=["fwd_ret_5d"])
    res_lo = block_bootstrap_mean(extreme_low["fwd_ret_5d"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
    res_hi = block_bootstrap_mean(extreme_high["fwd_ret_5d"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
    print(f"  Extreme-low (n={len(extreme_low)}), 5d: mean={res_lo.point_estimate:+.2f}, p={res_lo.p_value:.4f}")
    print(f"  Extreme-high (n={len(extreme_high)}), 5d: mean={res_hi.point_estimate:+.2f}, p={res_hi.p_value:.4f}")

    print("\n=== Check 4: regime breakdown by year, stretched-low subset, 5d horizon ===")
    sl2 = stretched_low.dropna(subset=["fwd_ret_5d"]).copy()
    sl2["year"] = sl2.index.year
    for yr in sorted(sl2["year"].unique()):
        sub = sl2[sl2["year"] == yr]
        if len(sub) < 15:
            continue
        t, p = stats.ttest_1samp(sub["fwd_ret_5d"], 0)
        print(f"  {yr}: n={len(sub)}, naive mean={sub['fwd_ret_5d'].mean():+.2f}, naive p={p:.4f} "
              "(naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
