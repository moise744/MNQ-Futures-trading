"""Phase 8 follow-up: ATR-based (wider) stop vs. the naive breakout-day-low
stop already tested for Hypothesis S, plus a risk-adjusted (not just raw
mean) comparison including the no-stop baseline.

Directly answers RESEARCH_RULES.md 0.18's still-open research question ("ATR's
evidentiary status for stop placement... assumed neither useful nor useless
-- researched") in the concrete context of an already-SUPPORTED mechanism,
rather than testing ATR in the abstract. Motivated by
PHASE8_HYPOTHESIS_S_STRATEGY_ENGINEERING.md's own finding: the naive stop
(breakout day's own low - 1 bucket) hurt mean return because the mechanism's
own thesis implies price often probes deeper before reverting -- a WIDER,
volatility-scaled stop is the natural next candidate to test, per RESEARCH_RULES.md
0.2's head-to-head-testing requirement (not assumed to be better without
being checked).

ATR: standard Wilder-smoothed 14-day True Range on daily bars, causal (no
lookahead -- computed through day t-1, applied to day t's entry). Verified
via boundary/consistency check (descriptive stats, not a hardcoded
external reference value, since none is independently available here) per
this project's own "verify via boundary case" discipline.

Diagnostic, not logged against the variant budget.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MIN_GAP = 5
STOP_BUFFER_POINTS = 5.0
ATR_PERIOD = 14
ATR_MULTIPLE = 2.0
POINT_VALUE_USD = 2.0


def wilder_atr(high: np.ndarray, low: np.ndarray, close: np.ndarray, period: int) -> np.ndarray:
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
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()
    minute["date_only"] = minute.index.date

    records = []
    for day, g in minute.groupby("date_only"):
        if len(g) < 30:
            continue
        poc, vah, val = compute_value_area(g["close"].to_numpy(), g["volume"].to_numpy(), BUCKET_SIZE, VALUE_AREA_PCT)
        if poc is None:
            continue
        records.append({"date_only": day, "val": val, "close": g["close"].iloc[-1],
                         "low": g["low"].min(), "high": g["high"].max()})
    profile = pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)
    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]

    highs = profile["high"].to_numpy()
    lows = profile["low"].to_numpy()
    closes = profile["close"].to_numpy()

    atr = wilder_atr(highs, lows, closes, ATR_PERIOD)
    profile["atr"] = np.r_[np.nan, atr[:-1]]  # causal: use ATR as of the PRIOR day's close, not same-day (no lookahead)
    print("=== ATR sanity check (descriptive, no independent reference value available) ===")
    print(pd.Series(atr).describe().round(2).to_string())
    print()

    fwd_min_low = np.full(len(profile), np.nan)
    fwd_exit_close = np.full(len(profile), np.nan)
    for i in range(len(profile) - 5):
        fwd_min_low[i] = lows[i + 1:i + 6].min()
        fwd_exit_close[i] = closes[i + 5]
    profile["fwd_min_low_5d"] = fwd_min_low
    profile["fwd_ret_5d"] = fwd_exit_close - closes

    raw_sample = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    profile_idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw_sample["row_idx"] = raw_sample["date_only"].map(profile_idx_by_date)

    selected_rows = []
    last_taken_idx = -np.inf
    for _, row in raw_sample.iterrows():
        if row["row_idx"] - last_taken_idx >= MIN_GAP:
            selected_rows.append(row)
            last_taken_idx = row["row_idx"]
    eff_sample = pd.DataFrame(selected_rows).reset_index(drop=True).dropna(
        subset=["fwd_ret_5d", "fwd_min_low_5d", "atr"])
    print(f"Effective bets with ATR available: {len(eff_sample)}\n")

    # Candidate stops.
    eff_sample["stop_naive"] = eff_sample["low"] - STOP_BUFFER_POINTS
    eff_sample["stop_atr"] = eff_sample["close"] - ATR_MULTIPLE * eff_sample["atr"]

    print(f"Naive stop distance: median={( eff_sample['close']-eff_sample['stop_naive']).median():.2f} pts")
    print(f"ATR stop ({ATR_MULTIPLE}x{ATR_PERIOD}d ATR) distance: median="
          f"{(eff_sample['close']-eff_sample['stop_atr']).median():.2f} pts\n")

    results = {}
    for label, stop_col in [("No stop", None), ("Naive (day-low - 1 bucket)", "stop_naive"),
                             (f"ATR ({ATR_MULTIPLE}x{ATR_PERIOD}d)", "stop_atr")]:
        if stop_col is None:
            pnl = eff_sample["fwd_ret_5d"].to_numpy()
            stopped_frac = 0.0
        else:
            stop_level = eff_sample[stop_col].to_numpy()
            stop_dist = eff_sample["close"].to_numpy() - stop_level
            would_stop = eff_sample["fwd_min_low_5d"].to_numpy() <= stop_level
            pnl = np.where(would_stop, -stop_dist, eff_sample["fwd_ret_5d"].to_numpy())
            stopped_frac = would_stop.mean()
        mean, std = pnl.mean(), pnl.std(ddof=1)
        sharpe_per_bet = mean / std if std > 0 else np.nan
        results[label] = (mean, std, sharpe_per_bet, pnl.min(), stopped_frac)
        print(f"{label:<30} mean={mean:>+8.2f}  std={std:>8.2f}  SR/bet={sharpe_per_bet:>7.4f}  "
              f"worst={pnl.min():>+9.2f}  stopped_frac={stopped_frac:>6.1%}")

    print("\nDiagnostic (Phase 8 follow-up). Not logged against the variant budget.")


if __name__ == "__main__":
    main()
