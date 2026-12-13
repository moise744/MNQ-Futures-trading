"""Ad-hoc, budget-free reporting script: builds a full H_S (Value-Area
Breakdown Reversion) trade log under the DOCUMENTED/live ATR-stop
convention (matching scripts/hs_replay_validation.py's own "documented"
column, which is what RESEARCH_RULES.md's own published H_S figures use), then
derives:
  - a per-trade log (entry/exit date, hold days, stopped Y/N, points, $)
  - a REALIZED weekly P&L table (grouped by exit week)
  - a genuine mark-to-market DAILY equity curve (handles overlapping
    trades correctly by summing concurrently-open positions), enabling
    a real "losing days" count and daily drawdown -- H_S holds up to 5
    trading days per trade, so a literal 0/1-day "daily P&L" like
    Monday-RTH's does not exist; MTM is the honest way to answer "daily".

Not a hypothesis test, not logged against any variant budget -- a
demonstration/reporting script over the already-validated H_S signal,
mirroring scripts/mnq_caa1_daily_weekly_monthly_pnl.py's own precedent.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.phase8_hypothesis_s_atr_stop_comparison import wilder_atr, ATR_PERIOD, ATR_MULTIPLE, POINT_VALUE_USD
from scripts.phase8_hypothesis_s_full_correction_retest import MIN_GAP, HOLIDAY_MERGE_DATES

SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2024, 12, 31)
HOLD_BARS = 5


def build_signals(profile: pd.DataFrame) -> pd.DataFrame:
    profile = profile.copy()
    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]
    highs, lows, closes = profile["high"].to_numpy(), profile["low"].to_numpy(), profile["close"].to_numpy()
    profile["atr"] = wilder_atr(highs, lows, closes, ATR_PERIOD)

    raw = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw["row_idx"] = raw["date_only"].map(idx_by_date)
    sel, last = [], -np.inf
    for _, row in raw.iterrows():
        if row["row_idx"] - last >= MIN_GAP:
            sel.append(row)
            last = row["row_idx"]
    eff = pd.DataFrame(sel).reset_index(drop=True).dropna(subset=["atr"])
    eff["stop_atr"] = eff["close"] - ATR_MULTIPLE * eff["atr"]
    return eff, profile


def main():
    print(f"Loading MNQ 1-minute continuous front-month, {SAMPLE_START} -> {SAMPLE_END} ...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)

    eff, profile = build_signals(profile)
    print(f"Effective signals (post dedup/ATR dropna): {len(eff)}")

    lows = profile["low"].to_numpy()
    closes = profile["close"].to_numpy()
    dates = profile["date_only"].to_numpy()
    n_days = len(profile)

    trades = []
    for _, bet in eff.iterrows():
        i0 = int(bet["row_idx"])
        stop_level = float(bet["stop_atr"])
        entry_close = float(bet["close"])
        entry_date = bet["date_only"]
        exit_val = None
        exit_offset = None
        for offset in range(1, HOLD_BARS + 1):
            i = i0 + offset
            if i >= n_days:
                break
            if lows[i] <= stop_level:
                exit_val = stop_level
                exit_offset = offset
                break
        if exit_val is None:
            i = i0 + HOLD_BARS
            if i >= n_days:
                continue
            exit_val = closes[i]
            exit_offset = HOLD_BARS
        exit_date = dates[i0 + exit_offset]
        trades.append({
            "entry_date": entry_date, "exit_date": exit_date, "entry_row": i0,
            "exit_row": i0 + exit_offset, "hold_days": exit_offset,
            "was_stopped": exit_offset < HOLD_BARS,
            "entry_close": entry_close, "exit_price": exit_val,
            "gross_pts": exit_val - entry_close,
            "gross_usd": (exit_val - entry_close) * POINT_VALUE_USD,
        })
    tdf = pd.DataFrame(trades)
    tdf.to_csv("reports/hs_atr_stop_trade_log_2020_2024.csv", index=False)
    print(f"\nSaved {len(tdf)} trades -> reports/hs_atr_stop_trade_log_2020_2024.csv")

    print(f"\n{'='*70}\nOVERALL (2020-01-01 .. 2024-12-31, ATR-stop, documented/live convention)\n{'='*70}")
    print(f"n trades: {len(tdf)}  stopped: {tdf['was_stopped'].sum()} ({100*tdf['was_stopped'].mean():.1f}%)")
    print(f"win rate: {100*(tdf['gross_usd']>0).mean():.1f}%")
    print(f"mean $/trade: {tdf['gross_usd'].mean():+.2f}   median $/trade: {tdf['gross_usd'].median():+.2f}")
    print(f"total $: {tdf['gross_usd'].sum():+,.2f}")
    print(f"best trade: {tdf['gross_usd'].max():+,.2f}   worst trade: {tdf['gross_usd'].min():+,.2f}")
    print(f"mean hold days: {tdf['hold_days'].mean():.2f}")

    # --- Weekly (realized, grouped by exit week) ---
    tdf["exit_date"] = pd.to_datetime(tdf["exit_date"])
    tdf["iso_year"] = tdf["exit_date"].dt.isocalendar().year
    tdf["iso_week"] = tdf["exit_date"].dt.isocalendar().week
    weekly = tdf.groupby(["iso_year", "iso_week"])["gross_usd"].sum().reset_index()
    weekly["week_start"] = pd.to_datetime(
        weekly["iso_year"].astype(str) + "-W" + weekly["iso_week"].astype(str).str.zfill(2) + "-1",
        format="%G-W%V-%u")
    weekly = weekly.sort_values("week_start")
    weekly.to_csv("reports/hs_atr_stop_weekly_pnl_2020_2024.csv", index=False)
    print(f"\n{'='*70}\nWEEKLY (realized P&L by exit week, {len(weekly)} active weeks)\n{'='*70}")
    print(f"profitable weeks: {(weekly['gross_usd']>0).sum()} ({100*(weekly['gross_usd']>0).mean():.1f}%)")
    print(f"losing weeks: {(weekly['gross_usd']<0).sum()} ({100*(weekly['gross_usd']<0).mean():.1f}%)")
    print(f"flat weeks: {(weekly['gross_usd']==0).sum()}")
    print(f"best week: {weekly['gross_usd'].max():+,.2f} on {weekly.loc[weekly['gross_usd'].idxmax(),'week_start'].date()}")
    print(f"worst week: {weekly['gross_usd'].min():+,.2f} on {weekly.loc[weekly['gross_usd'].idxmin(),'week_start'].date()}")
    print(f"mean weekly: {weekly['gross_usd'].mean():+.2f}   median weekly: {weekly['gross_usd'].median():+.2f}")

    # --- Daily mark-to-market equity curve (handles overlapping trades) ---
    daily_delta = np.zeros(n_days)
    for _, t in tdf.iterrows():
        i0, i1 = int(t["entry_row"]), int(t["exit_row"])
        prev_mark = t["entry_close"]
        for i in range(i0 + 1, i1 + 1):
            mark = t["exit_price"] if i == i1 else closes[i]
            daily_delta[i] += (mark - prev_mark) * POINT_VALUE_USD
            prev_mark = mark
    daily = pd.DataFrame({"date": dates, "mtm_pnl_usd": daily_delta})
    daily = daily[daily["mtm_pnl_usd"] != 0.0].reset_index(drop=True)  # only days with an open/closing position
    daily["equity"] = daily["mtm_pnl_usd"].cumsum()
    daily["peak"] = daily["equity"].cummax()
    daily["drawdown"] = daily["equity"] - daily["peak"]
    daily.to_csv("reports/hs_atr_stop_daily_mtm_2020_2024.csv", index=False)
    print(f"\n{'='*70}\nDAILY MARK-TO-MARKET (only days with an open/closing position, n={len(daily)})\n{'='*70}")
    print(f"up days: {(daily['mtm_pnl_usd']>0).sum()} ({100*(daily['mtm_pnl_usd']>0).mean():.1f}%)")
    print(f"down days: {(daily['mtm_pnl_usd']<0).sum()} ({100*(daily['mtm_pnl_usd']<0).mean():.1f}%)")
    print(f"best day: {daily['mtm_pnl_usd'].max():+,.2f} on {daily.loc[daily['mtm_pnl_usd'].idxmax(),'date']}")
    print(f"worst day: {daily['mtm_pnl_usd'].min():+,.2f} on {daily.loc[daily['mtm_pnl_usd'].idxmin(),'date']}")
    print(f"max MTM drawdown: {daily['drawdown'].min():+,.2f}")
    print(f"final equity: {daily['equity'].iloc[-1]:+,.2f}")

    # --- Yearly ---
    tdf["exit_year"] = tdf["exit_date"].dt.year
    yearly = tdf.groupby("exit_year")["gross_usd"].agg(["sum", "count", "mean"])
    print(f"\n{'='*70}\nYEARLY (by exit year)\n{'='*70}")
    print(yearly)

    # --- Streaks (trade-level) ---
    signs = np.sign(tdf.sort_values("exit_date")["gross_usd"].to_numpy())
    max_win_streak = max_loss_streak = cur = 0
    cur_sign = 0
    for s in signs:
        if s == cur_sign and s != 0:
            cur += 1
        else:
            cur = 1
            cur_sign = s
        if s > 0:
            max_win_streak = max(max_win_streak, cur)
        elif s < 0:
            max_loss_streak = max(max_loss_streak, cur)
    print(f"\nlongest winning streak (trades): {max_win_streak}")
    print(f"longest losing streak (trades): {max_loss_streak}")


if __name__ == "__main__":
    main()
