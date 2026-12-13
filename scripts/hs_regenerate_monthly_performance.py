"""Regenerates H_S's own `strategies/H_S_value_area_breakdown_reversion/
monthly_performance.csv` on the CORRECTED (n=141) signal construction --
the existing file on disk was computed on the original, pre-bug-fix n=171
construction and is stale (flagged in
`reports/MNQ_INTRADAY_TRADABILITY_ASSESSMENT_2026-08-13.md` Section 2).

Reuses, unmodified: the corrected trading-date construction
(`build_fully_corrected_profile`'s own date-adjustment logic, imported via
its module) and the naive/ATR stop P&L methodology already established in
`scripts/phase8_hypothesis_s_atr_stop_comparison.py` (STOP_BUFFER_POINTS=5,
ATR_PERIOD=14, ATR_MULTIPLE=2.0, POINT_VALUE_USD=2.0) -- no new stop
convention invented here, only the underlying signal sample corrected.

Diagnostic/maintenance, not logged against the variant budget.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT
from scripts.phase8_hypothesis_s_atr_stop_comparison import wilder_atr, ATR_PERIOD, ATR_MULTIPLE, \
    STOP_BUFFER_POINTS, POINT_VALUE_USD
from scripts.phase8_hypothesis_s_full_correction_retest import HOLIDAY_MERGE_DATES, MIN_GAP

OUT_PATH = "strategies/H_S_value_area_breakdown_reversion/monthly_performance.csv"


def build_corrected_ohlc_profile(minute: pd.DataFrame) -> pd.DataFrame:
    """Same corrected trading-date construction as build_fully_corrected_profile,
    extended to also capture high/low/open (needed for the naive/ATR stop
    calculation, not just close/val)."""
    m = minute.copy()
    ny_index = m.index.tz_convert("America/New_York")
    ny_date = np.array(ny_index.date, dtype=object)
    ny_weekday = ny_index.to_series(index=m.index).dt.weekday.to_numpy()
    adjusted_date = ny_date.copy()
    for i in np.where(ny_weekday == 6)[0]:
        adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    for i in range(len(adjusted_date)):
        if ny_date[i] in HOLIDAY_MERGE_DATES:
            adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    m["trading_date"] = adjusted_date

    records = []
    for day, g in m.groupby("trading_date"):
        if len(g) < 30:
            continue
        poc, vah, val = compute_value_area(g["close"].to_numpy(), g["volume"].to_numpy(), BUCKET_SIZE, VALUE_AREA_PCT)
        if poc is None:
            continue
        records.append({"date_only": day, "val": val, "close": g["close"].iloc[-1],
                         "high": g["high"].max(), "low": g["low"].min(), "n_bars": len(g)})
    return pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023 (corrected construction)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    profile = build_corrected_ohlc_profile(minute)
    print(f"Corrected daily profile rows: {len(profile)}")

    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]
    closes = profile["close"].to_numpy()
    highs = profile["high"].to_numpy()
    lows = profile["low"].to_numpy()
    profile["fwd_ret_5d"] = np.r_[closes[5:] - closes[:-5], [np.nan] * 5]
    fwd_min_low = np.full(len(profile), np.nan)
    for i in range(len(profile) - 5):
        fwd_min_low[i] = lows[i + 1:i + 6].min()
    profile["fwd_min_low_5d"] = fwd_min_low

    atr = wilder_atr(highs, lows, closes, ATR_PERIOD)
    profile["atr"] = atr  # same-day ATR used as entry-day's own ATR, matching atr_stop_comparison.py's own convention

    raw_sample = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw_sample["row_idx"] = raw_sample["date_only"].map(idx_by_date)

    selected, last = [], -np.inf
    for _, row in raw_sample.iterrows():
        if row["row_idx"] - last >= MIN_GAP:
            selected.append(row)
            last = row["row_idx"]
    eff_sample = pd.DataFrame(selected).reset_index(drop=True).dropna(
        subset=["fwd_ret_5d", "fwd_min_low_5d", "atr"])
    print(f"Effective bets (fully corrected, matching Hypothesis S's own n=141): {len(eff_sample)}")

    eff_sample["stop_naive"] = eff_sample["low"] - STOP_BUFFER_POINTS
    eff_sample["stop_atr"] = eff_sample["close"] - ATR_MULTIPLE * eff_sample["atr"]

    stop_level_naive = eff_sample["stop_naive"].to_numpy()
    would_stop_naive = eff_sample["fwd_min_low_5d"].to_numpy() <= stop_level_naive
    stop_dist_naive = eff_sample["close"].to_numpy() - stop_level_naive
    eff_sample["naive_pnl"] = np.where(would_stop_naive, -stop_dist_naive, eff_sample["fwd_ret_5d"])

    stop_level_atr = eff_sample["stop_atr"].to_numpy()
    would_stop_atr = eff_sample["fwd_min_low_5d"].to_numpy() <= stop_level_atr
    stop_dist_atr = eff_sample["close"].to_numpy() - stop_level_atr
    eff_sample["atr_pnl"] = np.where(would_stop_atr, -stop_dist_atr, eff_sample["fwd_ret_5d"])

    eff_sample["entry_month"] = pd.to_datetime(eff_sample["date_only"]).dt.to_period("M").astype(str)
    monthly = eff_sample.groupby("entry_month").agg(
        naive_sum_pts=("naive_pnl", "sum"), naive_trades=("naive_pnl", "count"), naive_avg_pts=("naive_pnl", "mean"),
        atr_sum_pts=("atr_pnl", "sum"), atr_trades=("atr_pnl", "count"), atr_avg_pts=("atr_pnl", "mean"),
    ).reset_index()
    monthly["naive_sum_usd"] = monthly["naive_sum_pts"] * POINT_VALUE_USD
    monthly["atr_sum_usd"] = monthly["atr_sum_pts"] * POINT_VALUE_USD

    monthly.to_csv(OUT_PATH, index=False)
    print(f"\nWrote {len(monthly)} months to {OUT_PATH}")

    print("\n=== Monthly consistency, CORRECTED (n=141) construction ===")
    n_months = len(monthly)
    for label, col in [("Naive stop", "naive_sum_pts"), ("ATR stop", "atr_sum_pts")]:
        pos = (monthly[col] > 0).sum()
        print(f"{label}: {pos}/{n_months} = {100*pos/n_months:.1f}% profitable months, "
              f"worst={monthly[col].min():+.2f}, best={monthly[col].max():+.2f}, "
              f"mean={monthly[col].mean():+.2f}, std={monthly[col].std():.2f}")

    print("\n=== Comparison to the STALE (pre-correction, n=171) figures on disk before this run ===")
    print("Naive: was 52.1% profitable months (25/48), worst -529.00, best +1037.50")
    print("ATR:   was 68.8% profitable months (33/48), worst -1029.14, best +1392.00")


if __name__ == "__main__":
    main()
