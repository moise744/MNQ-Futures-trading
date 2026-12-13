"""Discovery-phase evidence-gathering: multi-day volume-price divergence
-- a Template C candidate (multi-day, MNQ's own price action), genuinely
distinct from every other Template C candidate tried (H_S: Value Area
breakdown; day-type momentum: disconfirmed; MA-stretch: null; day-over-day
POC migration: null). This uses accumulated up/down volume, not price
distribution or moving averages.

Mechanism: a classic, real technical concept (accumulation/distribution
divergence) -- a price advance confirmed by strong up-volume reflects
broad participation and should persist; a price advance on weak/declining
volume ("divergence") reflects thin, unconvinced participation and is
more likely to fail. Named loser: momentum-chasers who buy a price
advance without checking whether volume genuinely confirms it.

Construction: over a trailing 10-day window, sum volume on up-days
(close>open) minus volume on down-days (close<open), normalized by total
volume in the window (a volume-flow ratio, -1 to +1). Compare this to the
window's own price trend direction: CONFIRMED (volume flow agrees with
price direction) vs. DIVERGENT (volume flow disagrees with price
direction, e.g. price up but volume flow negative).

Data: MNQ's own already-owned 1-minute OHLCV, resampled daily. Zero new
data cost. Not a pre-registered hypothesis test. Block-bootstrap
significance throughout. No decision rule. Not logged against the variant
budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

WINDOW = 10
HORIZONS = {"1d": 1, "5d": 5, "20d": 20}


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023), resampling to daily...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"open": "first", "close": "last", "volume": "sum"}).dropna()

    daily["day_dir"] = np.sign(daily["close"] - daily["open"])
    daily["up_vol"] = np.where(daily["day_dir"] > 0, daily["volume"], 0.0)
    daily["down_vol"] = np.where(daily["day_dir"] < 0, daily["volume"], 0.0)

    daily["trailing_up_vol"] = daily["up_vol"].rolling(WINDOW).sum().shift(1)
    daily["trailing_down_vol"] = daily["down_vol"].rolling(WINDOW).sum().shift(1)
    daily["trailing_total_vol"] = daily["volume"].rolling(WINDOW).sum().shift(1)
    daily["vol_flow_ratio"] = (daily["trailing_up_vol"] - daily["trailing_down_vol"]) / daily["trailing_total_vol"]

    daily["trailing_price_trend"] = daily["close"].diff(WINDOW).shift(1)  # causal: prior WINDOW days' own price change

    daily = daily.dropna(subset=["vol_flow_ratio", "trailing_price_trend"])
    print(f"  {len(daily)} days with valid trailing volume-flow and price-trend measures\n")

    # CONFIRMED: price trend and volume flow agree in sign. DIVERGENT: they disagree.
    daily["confirmed"] = np.sign(daily["trailing_price_trend"]) == np.sign(daily["vol_flow_ratio"])

    up_trend = daily[daily["trailing_price_trend"] > 0]
    print(f"Up-trend days: {len(up_trend)} (confirmed by volume: {int(up_trend['confirmed'].sum())}, "
          f"divergent: {int((~up_trend['confirmed']).sum())})\n")

    closes = daily["close"].to_numpy()
    for label, h in HORIZONS.items():
        fwd = np.r_[closes[h:] - closes[:-h], [np.nan] * h]
        daily[f"fwd_ret_{label}"] = fwd

    up_trend2 = daily[daily["trailing_price_trend"] > 0]
    confirmed_up2 = up_trend2[up_trend2["confirmed"]]
    divergent_up2 = up_trend2[~up_trend2["confirmed"]]

    print("=== Check 1: after an UP-TREND, does volume-CONFIRMED continuation outperform "
          "volume-DIVERGENT (weak-volume) continuation? ===")
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        for name, sub in [("Confirmed (strong volume)", confirmed_up2), ("Divergent (weak volume)", divergent_up2)]:
            s = sub.dropna(subset=[col])
            res = block_bootstrap_mean(s[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
            print(f"  {label} / {name}: n={len(s)}, mean={res.point_estimate:+.2f} pts, p={res.p_value:.4f}")

    print("\n=== Check 2: regime breakdown by year, 5d horizon, divergent-up days ===")
    dv2 = divergent_up2.dropna(subset=["fwd_ret_5d"]).copy()
    dv2["year"] = dv2.index.year
    for yr in sorted(dv2["year"].unique()):
        sub = dv2[dv2["year"] == yr]
        if len(sub) < 15:
            continue
        t, p = stats.ttest_1samp(sub["fwd_ret_5d"], 0)
        print(f"  {yr}: n={len(sub)}, naive mean={sub['fwd_ret_5d'].mean():+.2f}, naive p={p:.4f} "
              "(naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
