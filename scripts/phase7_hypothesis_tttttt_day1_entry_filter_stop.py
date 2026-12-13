"""MNQ Phase 7 (Execution/Risk-Management Research) -- Hypothesis TTTTTT
with a TWO-PHASE stop design: a small, research-derived stop active ONLY
on the entry day (day 1 of the 10-day hold), filtering out entries that
are immediately, decisively wrong; NO stop for days 2-10, letting the
multi-day drift play out exactly as the already-validated no-stop design
does. Genuinely distinct from both the already-tested full-hold 1.5xATR
stop (a downgrade on both blocks) and the already-tested same-day-only
scalp (no significant same-day edge alone) -- this tests neither of
those, it tests whether FILTERING OUT bad day-1 entries, while keeping
the proven no-stop policy for the remainder of the hold, improves the
risk-adjusted profile.

The day-1 stop distance (85 points) is derived from the already-computed
Discovery-phase MAE distribution on 'go' days (median MAE from the open
= -83pt, rounded to a clean 85pt) -- frozen BEFORE this specific test is
run, per RESEARCH_RULES.md 0.7/0.19/0.20. Stage 2 execution research, NOT logged
against the variant budget (RESEARCH_RULES.md 0.14).
"""
from __future__ import annotations

import sys
from datetime import date

sys.path.insert(0, ".")

import pandas as pd

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_tttttt_ndx_insider_flow import build_daily_close, load_insider_signal

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
ENTRY_MEDIAN_WINDOW = 252
HOLD_DAYS = 10
DAY1_STOP_PTS = 85.0  # frozen from the already-computed median MAE on 'go' days (-83pt), before this test
COST_TIERS_PTS = {"LOW": 0.5, "MEDIUM": 1.0, "HIGH": 2.0}


def build_daily_ohlc(start: date, end: date) -> pd.DataFrame:
    rth = build_rth_bars(start, end)
    g = rth.groupby("trading_date")
    daily = pd.DataFrame({"open": g["open"].first(), "high": g["high"].max(),
                           "low": g["low"].min(), "close": g["close"].last()})
    daily.index = pd.to_datetime(daily.index)
    return daily.sort_index()


def build_trades(daily: pd.DataFrame, insider_signal: pd.Series, trailing_median: pd.Series,
                  apply_day1_filter: bool) -> pd.DataFrame:
    """Genuinely sequential (non-overlapping) trades, matching TTTTTT's
    own already-published convention. If apply_day1_filter, a position
    entered at day 1's own open is stopped out AT THE OPEN PRICE MINUS
    DAY1_STOP_PTS if day 1's own low breaches that level -- checked ONLY
    on day 1; days 2-10 have no stop at all, matching the original
    already-validated design exactly."""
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
        if insider_signal.loc[ins_before[-1]] <= trailing_median.loc[med_before[-1]]:
            i += 1
            continue

        entry_price = daily.loc[t, "open"]
        stopped_day1 = False
        if apply_day1_filter:
            day1_stop_level = entry_price - DAY1_STOP_PTS
            if daily.loc[t, "low"] <= day1_stop_level:
                stopped_day1 = True
                exit_price = day1_stop_level
                exit_reason = "day1_stop"

        if not stopped_day1:
            exit_t = dates[i + HOLD_DAYS]
            exit_price = daily.loc[exit_t, "close"]
            exit_reason = "time"

        gross_pts = exit_price - entry_price
        trades.append({"entry_date": t, "gross_pts": gross_pts, "exit_reason": exit_reason})
        i += HOLD_DAYS

    return pd.DataFrame(trades)


def summarize(trades: pd.DataFrame, cost_pts: float, label: str) -> None:
    if len(trades) == 0:
        print(f"  {label}: 0 trades")
        return
    net = trades["gross_pts"] - cost_pts
    win_rate = (net > 0).mean()
    mean_net = net.mean()
    std_net = net.std(ddof=1) if len(net) > 1 else float("nan")
    sharpe_like = mean_net / std_net if std_net and std_net > 0 else float("nan")
    cum = net.cumsum()
    max_dd = (cum - cum.cummax()).min()
    day1_stop_rate = (trades["exit_reason"] == "day1_stop").mean() if "day1_stop" in trades["exit_reason"].values else 0.0
    print(f"  {label}: n={len(trades)}  win_rate={win_rate:.3f}  mean_net={mean_net:+.2f}pt  "
          f"total_net={net.sum():+.2f}pt  sharpe_like={sharpe_like:.3f}  max_dd={max_dd:+.2f}pt  "
          f"day1_stop_rate={day1_stop_rate:.1%}")


def _self_test():
    """A synthetic trade whose own day-1 low breaches the frozen stop
    level must exit immediately at that level, never reaching day 10; a
    trade that survives day 1 must run the full HOLD_DAYS with no
    further stop check, even if a LATER day's own low would have
    breached the identical level (proving days 2-10 are genuinely
    unprotected, matching the original no-stop design)."""
    dates = pd.date_range("2020-02-03", periods=15, freq="B")
    daily = pd.DataFrame({"open": [100.0] * 15, "close": [100.0] * 15,
                           "low": [100.0] * 15, "high": [100.0] * 15}, index=dates)
    daily.loc[dates[0], "low"] = 100.0 - DAY1_STOP_PTS - 5  # breaches on day 1 itself
    daily.loc[dates[10], "close"] = 130.0

    insider_signal = pd.Series({dates[0] - pd.Timedelta(days=1): 5.0})
    trailing_median = pd.Series({dates[0] - pd.Timedelta(days=1): 1.0})
    trades = build_trades(daily, insider_signal, trailing_median, apply_day1_filter=True)
    assert len(trades) == 1, len(trades)
    assert trades.iloc[0]["exit_reason"] == "day1_stop", trades.iloc[0]["exit_reason"]
    assert abs(trades.iloc[0]["gross_pts"] - (-DAY1_STOP_PTS)) < 1e-9, trades.iloc[0]["gross_pts"]

    # Now a second scenario: day 1 survives, but a LATER day (day 5) dips just as far -- must NOT stop out.
    daily2 = daily.copy()
    daily2.loc[dates[0], "low"] = 100.0  # day 1 survives
    daily2.loc[dates[5], "low"] = 100.0 - DAY1_STOP_PTS - 5  # a later day breaches the identical level
    trades2 = build_trades(daily2, insider_signal, trailing_median, apply_day1_filter=True)
    assert len(trades2) == 1, len(trades2)
    assert trades2.iloc[0]["exit_reason"] == "time", trades2.iloc[0]["exit_reason"]  # NOT stopped, rides to day 10
    assert abs(trades2.iloc[0]["gross_pts"] - (130.0 - 100.0)) < 1e-9, trades2.iloc[0]["gross_pts"]
    print("Self-test passed: a day-1 breach exits immediately at the stop level; an identical breach on a "
          "LATER day (2-10) is correctly ignored, confirming the filter applies ONLY to day 1.")


def main():
    _self_test()

    insider_signal = load_insider_signal()
    trailing_median = insider_signal.rolling(ENTRY_MEDIAN_WINDOW, min_periods=30).median()

    for label, start, end in [("DEV BLOCK (2020-2023)", DEV_START, DEV_END), ("VALIDATION BLOCK (2024)", VALID_START, VALID_END)]:
        print(f"\n{'='*70}\n{label}\n{'='*70}")
        daily = build_daily_ohlc(start, end)

        no_filter = build_trades(daily, insider_signal, trailing_median, apply_day1_filter=False)
        with_filter = build_trades(daily, insider_signal, trailing_median, apply_day1_filter=True)

        print("\n-- NO DAY-1 FILTER (baseline, entry at open instead of close, full 10-day hold, no stop) --")
        for tier, cost in COST_TIERS_PTS.items():
            summarize(no_filter, cost, f"{tier} cost")

        print(f"\n-- WITH DAY-1 ENTRY FILTER ({DAY1_STOP_PTS}pt stop, day 1 only) --")
        for tier, cost in COST_TIERS_PTS.items():
            summarize(with_filter, cost, f"{tier} cost")


if __name__ == "__main__":
    main()
