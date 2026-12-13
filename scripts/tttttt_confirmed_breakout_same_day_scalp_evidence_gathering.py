"""Discovery-phase (RESEARCH_RULES.md 0.15/0.20), budget-free evidence-gathering,
following directly from `TTTTTT_CONFIRMATION_ENTRY_EVIDENCE_GATHERING.md`:
that check found the CONFIRMED subset's own SAME-DAY return (not the
10-day forward return) is itself strong and significant (mean +53.59pt,
p=0.0000, win rate 71.7%, n=332) -- a genuinely different, not-yet-tested
trade shape from anything tried so far: enter AT the intraday breakout-
confirmation moment itself (not at the day's open), hold only to the
close (a true same-day scalp), with a stop derived from THIS specific
population's own measured MAE -- not the full "go" population's MAE,
which mixes in the "unconfirmed" days that are known to behave
completely differently.

DEV BLOCK ONLY (2020-2023). Not a hypothesis test; no variant-budget cost.
"""
from __future__ import annotations

import sys
from datetime import date

sys.path.insert(0, ".")

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_tttttt_ndx_insider_flow import load_insider_signal

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
REF_MINUTES = 15


def build_go_trading_dates() -> set:
    """Reuses the exact frozen TTTTTT entry condition (252-day trailing
    causal median) and maps each qualifying signal date to the next
    actual MNQ trading day -- identical to
    intraday_scalp_translation_evidence_gathering.py's own construction."""
    insider_signal = load_insider_signal()
    trailing_median = insider_signal.rolling(252, min_periods=30).median()
    qualifying_signal_dates = insider_signal.index[
        (insider_signal > trailing_median) & trailing_median.notna()
    ]

    rth = build_rth_bars(DEV_START, DEV_END)
    rth["trading_date"] = pd.to_datetime(rth["trading_date"])
    trading_dates = sorted(rth["trading_date"].unique())

    go_dates = set()
    td_arr = pd.DatetimeIndex(trading_dates)
    for sig_date in qualifying_signal_dates:
        later = td_arr[td_arr > sig_date]
        if len(later) == 0:
            continue
        go_dates.add(later[0])
    return go_dates, rth


def build_confirmed_same_day_trades(rth: pd.DataFrame, go_dates: set) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        if d not in go_dates:
            continue
        day_bars = day_bars.sort_values("ny_time").reset_index(drop=True) if "ny_time" in day_bars.columns else day_bars.reset_index(drop=True)
        n = len(day_bars)
        if n < REF_MINUTES + 5:
            continue
        opens = day_bars["open"].to_numpy()
        highs = day_bars["high"].to_numpy()
        lows = day_bars["low"].to_numpy()
        closes = day_bars["close"].to_numpy()
        ref_high = highs[:REF_MINUTES].max()

        conf_i = None
        for i in range(REF_MINUTES, n - 1):
            if closes[i] > ref_high:
                conf_i = i
                break
        if conf_i is None:
            continue

        entry_i = conf_i + 1
        if entry_i >= n:
            continue
        entry_price = opens[entry_i]
        path_lows = lows[entry_i:]
        path_highs = highs[entry_i:]
        mae = float(path_lows.min() - entry_price)
        mfe = float(path_highs.max() - entry_price)
        exit_price = closes[-1]
        trade_return = exit_price - entry_price
        rows.append({
            "date": d, "entry_i": entry_i, "n_bars": n,
            "entry_price": entry_price, "mae": mae, "mfe": mfe,
            "unstopped_return": trade_return,
        })
    return pd.DataFrame(rows)


def apply_stop(df: pd.DataFrame, stop_distance: float) -> pd.DataFrame:
    """A fixed-point stop (in MNQ points) applied to each already-computed
    trade: if the trade's own MAE breached -stop_distance at any point,
    the trade exits at -stop_distance instead of its own unstopped
    return; otherwise the unstopped return stands."""
    out = df.copy()
    stopped = out["mae"] <= -stop_distance
    out["stopped_return"] = np.where(stopped, -stop_distance, out["unstopped_return"])
    out["exit_reason"] = np.where(stopped, "stop", "close")
    return out


def test_series(series: pd.Series, label: str):
    gate = block_bootstrap_mean(series.tolist(), block_size=1, n_bootstrap=3000, seed=0)
    print(f"  {label}: n={len(series)}  mean={gate.point_estimate:+.4f}pt  p={gate.p_value:.4f}  "
          f"win_rate={(series > 0).mean():.1%}")


def main():
    print("Building the frozen TTTTTT 'go' trading-day set (dev block) ...")
    go_dates, rth = build_go_trading_dates()
    print(f"Go trading days: {len(go_dates)}")

    print("\nBuilding confirmed-breakout same-day trades (enter at breakout, hold to close) ...")
    df = build_confirmed_same_day_trades(rth, go_dates)
    print(f"n confirmed-breakout trades: {len(df)}")

    print(f"\nMAE distribution (points, negative=adverse):")
    for q in [0.05, 0.10, 0.25, 0.50, 0.75]:
        print(f"  {int(q*100)}th percentile MAE: {df['mae'].quantile(q):+.2f}")
    print(f"  mean MAE: {df['mae'].mean():+.2f}")

    print(f"\nMFE distribution (points):")
    for q in [0.50, 0.75, 0.90]:
        print(f"  {int(q*100)}th percentile MFE: {df['mfe'].quantile(q):+.2f}")

    print("\n--- Unstopped (baseline) ---")
    test_series(df["unstopped_return"], "Unstopped")

    print("\n--- With stop, derived from this population's OWN measured MAE percentiles ---")
    for pct, label in [(0.05, "5th pct MAE"), (0.10, "10th pct MAE"), (0.25, "25th pct MAE")]:
        stop_distance = abs(df["mae"].quantile(pct))
        stopped = apply_stop(df, stop_distance)
        stop_rate = (stopped["exit_reason"] == "stop").mean()
        print(f"\n  Stop = {label} = {stop_distance:.2f}pt (stop_rate={stop_rate:.1%}):")
        test_series(stopped["stopped_return"], f"    stop={stop_distance:.0f}pt")

    df.to_csv("/tmp/confirmed_breakout_same_day_trades.csv", index=False)


if __name__ == "__main__":
    main()
