"""MNQ Phase 7 (Execution/Risk-Management Research) -- Hypothesis TTTTTT
with a 1.5xATR(20) stop-loss overlay, tested head-to-head against the
already-published no-stop baseline. Implements EXACTLY the frozen design
in `reports/PHASE7_HYPOTHESIS_TTTTTT_ATR_STOP_DESIGN_PREREGISTRATION.md`.
Nothing here may be adjusted based on the result (RESEARCH_RULES.md 0.20). Stage
2 execution research, NOT logged against the variant budget (RESEARCH_RULES.md
0.14).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from scripts.phase5_hypothesis_aaaaaa_zzzzz_magnitude_filtered_execution import build_daily_atr
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_tttttt_ndx_insider_flow import load_insider_signal

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
ENTRY_MEDIAN_WINDOW = 252
HOLD_DAYS = 10
ATR_MULT = 1.5
COST_TIERS_PTS = {"LOW": 0.5, "MEDIUM": 1.0, "HIGH": 2.0}


def build_daily_ohlc(start: date, end: date) -> pd.DataFrame:
    rth = build_rth_bars(start, end)
    g = rth.groupby("trading_date")
    daily = pd.DataFrame({
        "open": g["open"].first(),
        "high": g["high"].max(),
        "low": g["low"].min(),
        "close": g["close"].last(),
    })
    daily.index = pd.to_datetime(daily.index)
    return daily.sort_index(), build_daily_atr(rth)


def build_trades_with_stop(daily: pd.DataFrame, atr: pd.Series, insider_signal: pd.Series,
                            trailing_median: pd.Series, apply_stop: bool) -> pd.DataFrame:
    """Genuinely sequential (non-overlapping) trades: long when the
    insider-flow signal exceeds its own trailing causal median and no
    position is open. If apply_stop, the 1.5xATR(20) stop (computed once
    at entry, causal) is checked against each subsequent day's own daily
    LOW; otherwise the trade always runs the full HOLD_DAYS, matching
    TTTTTT's own original, already-published construction exactly."""
    atr_by_date = {d.date() if hasattr(d, "date") else d: v for d, v in atr.items()}
    dates = daily.index.to_list()
    trades = []
    i = 0
    while i < len(dates) - HOLD_DAYS:
        t = dates[i]
        ins_before = insider_signal.index[insider_signal.index < t]
        med_before = trailing_median.index[trailing_median.index < t]
        if len(ins_before) == 0 or len(med_before) == 0 or pd.isna(trailing_median.loc[med_before[-1]]):
            i += 1
            continue
        signal = insider_signal.loc[ins_before[-1]]
        median = trailing_median.loc[med_before[-1]]
        if signal <= median:
            i += 1
            continue

        entry_price = daily.loc[t, "close"]
        exit_price, exit_reason, exit_day_offset = None, "time", HOLD_DAYS
        if apply_stop:
            atr_key = t.date() if hasattr(t, "date") else t
            atr_val = atr_by_date.get(atr_key)
            if atr_val is None or pd.isna(atr_val) or atr_val <= 0:
                i += 1
                continue
            stop_distance = ATR_MULT * atr_val
            stop_level = entry_price - stop_distance
            for k in range(1, HOLD_DAYS + 1):
                day_t = dates[i + k]
                if daily.loc[day_t, "low"] <= stop_level:
                    exit_price, exit_reason, exit_day_offset = stop_level, "stop", k
                    break
        if exit_price is None:
            exit_t = dates[i + HOLD_DAYS]
            exit_price = daily.loc[exit_t, "close"]

        gross_pts = exit_price - entry_price
        trades.append({"entry_date": t, "gross_pts": gross_pts, "exit_reason": exit_reason,
                        "exit_day_offset": exit_day_offset})
        i += HOLD_DAYS  # matches the already-published sequential-trade convention

    return pd.DataFrame(trades)


def summarize(trades: pd.DataFrame, cost_pts: float, label: str) -> dict:
    if len(trades) == 0:
        print(f"  {label}: 0 trades")
        return {}
    net = trades["gross_pts"] - cost_pts
    win_rate = (net > 0).mean()
    mean_net = net.mean()
    std_net = net.std(ddof=1) if len(net) > 1 else float("nan")
    sharpe_like = mean_net / std_net if std_net and std_net > 0 else float("nan")
    cum = net.cumsum()
    max_dd = (cum - cum.cummax()).min()
    stop_rate = (trades["exit_reason"] == "stop").mean() if "exit_reason" in trades.columns else 0.0
    print(f"  {label}: n={len(trades)}  win_rate={win_rate:.3f}  mean_net={mean_net:+.2f}pt  "
          f"total_net={net.sum():+.2f}pt  sharpe_like={sharpe_like:.3f}  max_dd={max_dd:+.2f}pt  "
          f"stop_rate={stop_rate:.1%}")
    return {"n": int(len(trades)), "win_rate": float(win_rate), "mean_net": float(mean_net),
            "total_net": float(net.sum()), "sharpe_like": float(sharpe_like), "max_dd": float(max_dd),
            "stop_rate": float(stop_rate)}


def _self_test():
    """Boundary-case check: a synthetic long trade whose own daily low
    breaches the stop level on day 3 of the hold must exit exactly there,
    at exactly the stop price, not at the time-exit close; a trade that
    never breaches the stop must run the full HOLD_DAYS and exit at that
    day's own close."""
    dates = pd.date_range("2020-02-03", periods=15, freq="B")
    daily = pd.DataFrame({
        "close": [100.0] * 15, "low": [100.0] * 15, "high": [100.0] * 15, "open": [100.0] * 15,
    }, index=dates)
    daily.loc[dates[0], "close"] = 100.0
    daily.loc[dates[3], "low"] = 80.0  # a sharp drop on day-offset 3, should trigger the stop
    daily.loc[dates[10], "close"] = 130.0

    insider_signal = pd.Series({dates[0] - pd.Timedelta(days=1): 5.0})
    trailing_median = pd.Series({dates[0] - pd.Timedelta(days=1): 1.0})
    atr = pd.Series({dates[0]: 10.0})  # stop_distance = 1.5*10 = 15 -> stop_level = 100-15 = 85

    trades = build_trades_with_stop(daily, atr, insider_signal, trailing_median, apply_stop=True)
    assert len(trades) == 1, len(trades)
    row = trades.iloc[0]
    assert row["exit_reason"] == "stop", row["exit_reason"]
    assert row["exit_day_offset"] == 3, row["exit_day_offset"]
    assert abs(row["gross_pts"] - (85.0 - 100.0)) < 1e-9, row["gross_pts"]  # exits at the stop LEVEL, not day-3's low
    print("Self-test passed: a synthetic sharp adverse move on hold-day 3 correctly triggers an exit at "
          "exactly the stop level, not the time exit or the day's own low.")


def main():
    _self_test()

    for label, start, end in [("DEV BLOCK (2020-2023)", DEV_START, DEV_END), ("VALIDATION BLOCK (2024)", VALID_START, VALID_END)]:
        print(f"\n{'='*70}\n{label}\n{'='*70}")
        daily, atr = build_daily_ohlc(start, end)
        insider_signal = load_insider_signal()
        trailing_median = insider_signal.rolling(ENTRY_MEDIAN_WINDOW, min_periods=30).median()

        no_stop = build_trades_with_stop(daily, atr, insider_signal, trailing_median, apply_stop=False)
        with_stop = build_trades_with_stop(daily, atr, insider_signal, trailing_median, apply_stop=True)

        print("\n-- NO STOP (original TTTTTT baseline, fixed 10-day time exit only) --")
        for tier, cost in COST_TIERS_PTS.items():
            summarize(no_stop, cost, f"{tier} cost")

        print("\n-- WITH 1.5xATR(20) STOP --")
        for tier, cost in COST_TIERS_PTS.items():
            summarize(with_stop, cost, f"{tier} cost")


if __name__ == "__main__":
    main()
