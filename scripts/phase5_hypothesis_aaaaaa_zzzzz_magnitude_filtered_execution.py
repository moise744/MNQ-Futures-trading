"""Phase 5 -- Hypothesis AAAAAA: H_ZZZZZ's own signal, magnitude-filtered
(top tercile of |total_early_move|, dev-frozen threshold), with a genuine
executed-trade design (entry at 10:00 ET open, 1.5x-ATR(20) stop, exit at
RTH close). Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_AAAAAA_PREREGISTRATION.md`. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date, time, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_zzzzz_total_early_move_low_volume_mnq import build_combined_panel

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 2.0
ATR_WINDOW = 20
ATR_MULT = 1.5
WINDOW_START = time(10, 0)
WINDOW_END = time(16, 0)


def build_daily_atr(rth: pd.DataFrame) -> pd.Series:
    """RTH-session daily OHLC -> True Range -> rolling 20-day ATR, shifted by
    one day so the value available at any day's own 10:00 entry is strictly
    causal (known before that day's own session)."""
    g = rth.groupby("trading_date")
    daily = pd.DataFrame({
        "open": g["open"].first(),
        "high": g["high"].max(),
        "low": g["low"].min(),
        "close": g["close"].last(),
    })
    prev_close = daily["close"].shift(1)
    true_range = pd.concat([
        daily["high"] - daily["low"],
        (daily["high"] - prev_close).abs(),
        (daily["low"] - prev_close).abs(),
    ], axis=1).max(axis=1)
    atr20 = true_range.rolling(ATR_WINDOW).mean().shift(1)
    return atr20


def build_trades(rth: pd.DataFrame, qualifying: pd.DataFrame, atr_by_date: pd.Series) -> pd.DataFrame:
    """For each qualifying (magnitude-filtered, low-volume, ZZZZZ-signaled) day,
    enter at the 10:00 open in the signaled direction, apply a 1.5xATR(20)
    stop, exit at the stop or the RTH close, whichever comes first."""
    sign_map = dict(zip(qualifying["date"], np.sign(qualifying["total_early_move"])))
    rows = []
    for d, direction in sign_map.items():
        # NOTE: both `qualifying["date"]` and `atr_by_date`'s own index are plain
        # datetime.date objects (verified directly) -- do NOT wrap `d` in
        # pd.Timestamp() here, since a Timestamp key looked up against a
        # date-indexed Series silently returns None on every call (a real bug
        # caught this way on the first run: it produced n=0 qualifying trades
        # despite a known-nonzero underlying population, fixed before trusting
        # any result, per RESEARCH_RULES.md 0.7).
        atr = atr_by_date.get(d)
        if atr is None or pd.isna(atr) or atr <= 0:
            continue
        day_bars = rth[rth["trading_date"] == d].sort_values("ny_time")
        window_bars = day_bars[(day_bars["ny_time"] >= WINDOW_START) & (day_bars["ny_time"] <= WINDOW_END)]
        if len(window_bars) < 5:
            continue
        entry_price = window_bars["open"].iloc[0]
        stop_distance = ATR_MULT * atr
        stop_level = entry_price - stop_distance if direction > 0 else entry_price + stop_distance

        exit_price, exit_reason = None, None
        for _, bar in window_bars.iterrows():
            if direction > 0 and bar["low"] <= stop_level:
                exit_price, exit_reason = stop_level, "stop"
                break
            if direction < 0 and bar["high"] >= stop_level:
                exit_price, exit_reason = stop_level, "stop"
                break
        if exit_price is None:
            exit_price, exit_reason = window_bars["close"].iloc[-1], "close"

        trade_return = direction * (exit_price - entry_price)
        rows.append({"date": d, "direction": direction, "entry_price": entry_price,
                     "stop_distance": stop_distance, "exit_price": exit_price,
                     "exit_reason": exit_reason, "trade_return": trade_return})
    return pd.DataFrame(rows)


def qualifying_subset(rth_start: date, rth_end: date, load_start: date, load_end: date,
                       frozen_volume_threshold: float, frozen_magnitude_threshold: float | None):
    """Build H_ZZZZZ's own low-volume-filtered subset, then further restrict to
    the top tercile of |total_early_move| using the FROZEN (dev-derived, or
    None to derive it here on dev data itself) magnitude threshold."""
    merged = build_combined_panel(rth_start, rth_end, load_start, load_end)
    low_vol = merged[merged["volume_ratio"] < frozen_volume_threshold].copy()
    magnitude = low_vol["total_early_move"].abs()
    if frozen_magnitude_threshold is None:
        frozen_magnitude_threshold = float(magnitude.quantile(2 / 3))
        print(f"  Frozen (dev-derived) top-tercile |total_early_move| threshold: "
              f"{frozen_magnitude_threshold:.2f}pt")
    top = low_vol[magnitude >= frozen_magnitude_threshold].copy()
    return top, frozen_magnitude_threshold


def _self_test():
    """Synthetic boundary-case checks on build_trades's own entry/stop/exit
    logic, run BEFORE any real data is touched (RESEARCH_RULES.md 0.7 -- new
    construction code must be verified before its output is trusted)."""
    dates = pd.date_range("2024-01-02", periods=3, freq="B")
    rows = []
    for i, d in enumerate(dates):
        for minute in range(10 * 60, 16 * 60 + 1, 1):  # 10:00 to 16:00 inclusive, 1-min bars
            hh, mm = divmod(minute, 60)
            t = time(hh, mm)
            if i == 0:
                # Day 0: long signal, price drops hard and hits the stop.
                price = 100.0 - (minute - 10 * 60) * 0.5 if t <= time(11, 0) else 70.0
            elif i == 1:
                # Day 1: long signal, price rises steadily, never hits the stop -- exits at close.
                price = 100.0 + (minute - 10 * 60) * 0.1
            else:
                # Day 2: short signal, price rises hard and hits the stop.
                price = 100.0 + (minute - 10 * 60) * 0.5 if t <= time(11, 0) else 130.0
            rows.append({"trading_date": d.date(), "ny_time": t, "open": price, "high": price + 0.1,
                         "low": price - 0.1, "close": price})
    rth = pd.DataFrame(rows)

    qualifying = pd.DataFrame({"date": [dates[0].date(), dates[1].date(), dates[2].date()],
                                "total_early_move": [10.0, 10.0, -10.0]})  # long, long, short
    atr_by_date = pd.Series({dates[0].date(): 10.0, dates[1].date(): 10.0, dates[2].date(): 10.0})
    trades = build_trades(rth, qualifying, atr_by_date)
    assert len(trades) == 3, f"expected 3 test trades, got {len(trades)}"
    d0 = trades[trades["date"] == dates[0].date()].iloc[0]
    d1 = trades[trades["date"] == dates[1].date()].iloc[0]
    d2 = trades[trades["date"] == dates[2].date()].iloc[0]
    assert d0["exit_reason"] == "stop" and d0["trade_return"] < 0, "long day-0 should stop out, losing"
    assert d1["exit_reason"] == "close" and d1["trade_return"] > 0, "long day-1 should ride to close, winning"
    assert d2["exit_reason"] == "stop" and d2["trade_return"] < 0, "short day-2 should stop out, losing"
    print("Self-test passed: entry/stop/close-exit logic behaves correctly on synthetic data.")


def test_block(trades: pd.DataFrame, label: str):
    print(f"\n{'='*80}\n{label}\n{'='*80}")
    print(f"  Qualifying trades: n={len(trades)}")
    if len(trades) < 5:
        print("  Too few qualifying trades to test meaningfully.")
        return None
    gate = block_bootstrap_mean(trades["trade_return"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
    print(f"  mean={gate.point_estimate:+.4f}pt  p={gate.p_value:.4f}  "
          f"vs floor {MATERIALITY_FLOOR}pt: {'CLEARS' if gate.point_estimate > MATERIALITY_FLOOR else 'short'}")
    print(f"  Stop-hit rate: {(trades['exit_reason']=='stop').mean()*100:.1f}%")
    print(f"  Mean stop distance: {trades['stop_distance'].mean():.2f}pt")
    return gate


def main():
    _self_test()

    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    print("Loading RTH-only 1-minute bars and computing daily ATR(20)...")
    dev_rth = build_rth_bars(DEV_START, DEV_END)
    dev_atr = build_daily_atr(dev_rth)

    # H_ZZZZZ's own already-frozen dev-derived volume-ratio threshold, reused unchanged (RESEARCH_RULES.md 0.11).
    dev_combined = build_combined_panel(DEV_START, DEV_END, DEV_START - timedelta(days=10), DEV_END)
    frozen_volume_threshold = float(dev_combined["volume_ratio"].median())
    print(f"H_ZZZZZ's own frozen volume-ratio threshold (reused): {frozen_volume_threshold:.4f}")

    dev_top, frozen_mag_threshold = qualifying_subset(
        DEV_START, DEV_END, DEV_START - timedelta(days=10), DEV_END, frozen_volume_threshold, None)
    dev_trades = build_trades(dev_rth, dev_top, dev_atr)

    dev_gate = test_block(dev_trades, "GATE 1/2 -- DEV BLOCK")
    gate1_pass = dev_gate is not None and dev_gate.significant_at_05 and dev_gate.point_estimate > 0
    gate2_pass = dev_gate is not None and dev_gate.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev mean, predicted POSITIVE, p<0.05): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev cost floor, {MATERIALITY_FLOOR}pt): {'PASS' if gate2_pass else 'FAIL'}")

    valid_trades = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block, genuinely blind)")
        valid_rth = build_rth_bars(VALID_START, VALID_END)
        valid_atr = build_daily_atr(valid_rth)
        valid_top, _ = qualifying_subset(
            VALID_START, VALID_END, VALID_START - timedelta(days=10), VALID_END,
            frozen_volume_threshold, frozen_mag_threshold)
        valid_trades_df = build_trades(valid_rth, valid_top, valid_atr)
        valid_gate = test_block(valid_trades_df, "GATE 3 -- VALIDATION BLOCK (2024)")
        gate3_pass = valid_gate is not None and valid_gate.significant_at_05 and valid_gate.point_estimate > 0
        print(f"\nGate 3 (validation mean, predicted POSITIVE, p<0.05): {'PASS' if gate3_pass else 'FAIL'}")
        valid_trades = valid_trades_df["trade_return"].tolist() if len(valid_trades_df) else []
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*80}\nDECISION: {decision}\n{'='*80}")

    dev_returns = dev_trades["trade_return"].tolist() if len(dev_trades) else []
    logged_series = valid_trades if valid_trades is not None else dev_returns
    n_bets = len(dev_returns) if valid_trades is None else len(dev_returns) + len(valid_trades)
    trial = log_trial(
        hypothesis_id="H_AAAAAA_zzzzz_magnitude_filtered_execution_mnq",
        description="H_ZZZZZ's own signal (total_early_move, low-relative-opening-volume filtered), "
                    "restricted to the top tercile of |total_early_move| (dev-frozen threshold), with a "
                    "genuine executed-trade design: entry at 10:00 ET open, 1.5x-ATR(20) stop, exit at RTH "
                    "close. First execution-layer trial in the UUUUU/YYYYY/ZZZZZ family. Predicted POSITIVE.",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "atr_window": ATR_WINDOW, "atr_mult": ATR_MULT,
                    "materiality_floor": MATERIALITY_FLOOR,
                    "frozen_volume_threshold": frozen_volume_threshold,
                    "frozen_magnitude_threshold": frozen_mag_threshold},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="same_day_10am_to_close",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
