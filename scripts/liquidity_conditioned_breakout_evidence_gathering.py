"""Discovery-phase evidence-gathering: liquidity-conditioned intraday
breakout reliability -- a genuinely new candidate, confirmed via grep to
be untested as an actual claim (only passing mentions in reading notes).
Distinct from every other intraday candidate tried this session (IB
extension: range+volume at session start; volume spike: single-bar
anomaly; CS-spread: liquidity-spread level; POC migration: fair-value
reversion) -- this conditions an ordinary breakout signal's RELIABILITY
on WHEN during the day it fires, not on a volume/spread/POC feature of
the breakout itself.

Mechanism: MNQ's traded volume follows a well-documented U-shaped
intraday pattern -- heaviest near the US cash-equity open and close,
thinnest around US lunch hours (roughly 12:00-13:00 ET). A price
breakout (new N-bar high/low) that occurs during the thinnest-liquidity
window is more likely to be a low-conviction, easily-reversed move (few
participants, price can move on small size) than an identical breakout
during a high-liquidity window (broad participation required to move
price that much). Named loser: participants who treat every breakout
signal identically regardless of the liquidity conditions it occurred
under.

Data: MNQ's own already-owned 1-minute OHLCV. Zero new data cost. Not a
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

BREAKOUT_LOOKBACK = 60  # minutes
LOW_LIQUIDITY_HOURS = (12, 13)   # US lunch, ET
HIGH_LIQUIDITY_HOURS = [(9, 10), (15, 16)]  # US cash open/close windows, ET
HORIZONS = {"30m": 30, "60m": 60, "120m": 120}


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()

    print("Confirming the U-shaped intraday volume pattern (sanity check before using it as a "
          "conditioning variable)...")
    minute_et = minute.tz_convert("America/New_York")
    hourly_vol = minute.groupby(minute_et.index.hour)["volume"].mean()
    print(f"  Mean volume by ET hour (should be low near 12-13, high near 9-10 and 15-16):")
    print(f"  {hourly_vol.round(1).to_dict()}")

    print(f"\nComputing rolling {BREAKOUT_LOOKBACK}-min high/low breakout signals...")
    minute["roll_high"] = minute["close"].shift(1).rolling(BREAKOUT_LOOKBACK).max()
    minute["roll_low"] = minute["close"].shift(1).rolling(BREAKOUT_LOOKBACK).min()
    minute["breakout_up"] = minute["close"] > minute["roll_high"]
    minute["breakout_down"] = minute["close"] < minute["roll_low"]
    minute["breakout_dir"] = np.where(minute["breakout_up"], 1, np.where(minute["breakout_down"], -1, 0))

    minute["et_hour"] = minute_et.index.hour
    minute["is_low_liq"] = minute["et_hour"].isin(range(LOW_LIQUIDITY_HOURS[0], LOW_LIQUIDITY_HOURS[1]))
    minute["is_high_liq"] = minute["et_hour"].apply(
        lambda h: any(lo <= h < hi for lo, hi in HIGH_LIQUIDITY_HOURS))

    closes = minute["close"].to_numpy()
    for label, h in HORIZONS.items():
        fwd = np.r_[closes[h:] - closes[:-h], [np.nan] * h]
        minute[f"markout_{label}"] = fwd * minute["breakout_dir"]  # positive = continuation

    breakouts = minute[minute["breakout_dir"] != 0].dropna(subset=["roll_high", "roll_low"])
    low_liq_bo = breakouts[breakouts["is_low_liq"]]
    high_liq_bo = breakouts[breakouts["is_high_liq"]]
    print(f"\n  Total breakout events: {len(breakouts)}")
    print(f"  Low-liquidity-window breakouts (lunch): {len(low_liq_bo)}")
    print(f"  High-liquidity-window breakouts (open/close): {len(high_liq_bo)}")

    print("\n=== Check 1: does breakout continuation differ between low- and high-liquidity windows? "
          "(low-liquidity breakouts should show WEAKER continuation if the mechanism is real) ===")
    for label, h in HORIZONS.items():
        col = f"markout_{label}"
        for name, sub in [("Low-liquidity (lunch)", low_liq_bo), ("High-liquidity (open/close)", high_liq_bo)]:
            s = sub.dropna(subset=[col])
            res = block_bootstrap_mean(s[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
            print(f"  {label} / {name}: n={len(s)}, mean={res.point_estimate:+.3f} pts, p={res.p_value:.4f}")

    print("\n=== Check 2: regime breakdown by year, 60m horizon, low-liquidity breakouts ===")
    ll2 = low_liq_bo.dropna(subset=["markout_60m"]).copy()
    ll2["year"] = ll2.index.year
    for yr in sorted(ll2["year"].unique()):
        sub = ll2[ll2["year"] == yr]
        if len(sub) < 100:
            continue
        t, p = stats.ttest_1samp(sub["markout_60m"], 0)
        print(f"  {yr}: n={len(sub)}, naive mean={sub['markout_60m'].mean():+.3f}, naive p={p:.4f} "
              "(naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
