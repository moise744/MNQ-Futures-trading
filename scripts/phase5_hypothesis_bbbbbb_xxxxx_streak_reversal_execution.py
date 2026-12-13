"""Phase 5 -- Hypothesis BBBBBB: H_XXXXX's own signal (streak-length
exhaustion reversal), with a genuine executed-trade design (entry at the
qualifying day's own 09:30 ET RTH open, 1.5x-ATR(20) stop, exit at RTH
close). Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_BBBBBB_PREREGISTRATION.md`. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_aaaaaa_zzzzz_magnitude_filtered_execution import build_daily_atr
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.streak_length_reversal_evidence_gathering import _self_test as streak_self_test
from scripts.streak_length_reversal_evidence_gathering import build_daily_moves, build_streak_panel

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 2.0
ATR_WINDOW = 20
ATR_MULT = 1.5
STREAK_THRESHOLD = 3
WINDOW_START = time(9, 30)
WINDOW_END = time(16, 0)


def build_trades(rth: pd.DataFrame, qualifying: pd.DataFrame, atr_by_date: pd.Series) -> pd.DataFrame:
    """For each qualifying (streak >= 3) day, enter at the 09:30 open in the
    REVERSAL direction (-prior_streak_sign), apply a 1.5xATR(20) stop, exit
    at the stop or the RTH close, whichever comes first."""
    sign_map = dict(zip(qualifying["date"], -qualifying["prior_streak_sign"]))
    rows = []
    for d, direction in sign_map.items():
        atr = atr_by_date.get(d)  # both are plain datetime.date objects -- no pd.Timestamp wrap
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


def _self_test():
    """Synthetic boundary-case checks, run BEFORE any real data is touched
    (RESEARCH_RULES.md 0.7) -- mirrors H_AAAAAA's own self-test structure, adapted
    for the reversal direction and 09:30 entry."""
    dates = pd.date_range("2024-01-02", periods=3, freq="B")
    rows = []
    for i, d in enumerate(dates):
        for minute in range(9 * 60 + 30, 16 * 60 + 1, 1):
            hh, mm = divmod(minute, 60)
            t = time(hh, mm)
            if i == 0:
                # Day 0: reversal-long signal (prior streak was DOWN), price drops hard, hits the stop.
                price = 100.0 - (minute - (9 * 60 + 30)) * 0.5 if t <= time(11, 0) else 70.0
            elif i == 1:
                # Day 1: reversal-long signal, price rises steadily, never hits the stop -- exits at close.
                price = 100.0 + (minute - (9 * 60 + 30)) * 0.1
            else:
                # Day 2: reversal-short signal (prior streak was UP), price rises hard, hits the stop.
                price = 100.0 + (minute - (9 * 60 + 30)) * 0.5 if t <= time(11, 0) else 130.0
            rows.append({"trading_date": d.date(), "ny_time": t, "open": price, "high": price + 0.1,
                         "low": price - 0.1, "close": price})
    rth = pd.DataFrame(rows)

    # prior_streak_sign: -1 (down streak) for days 0,1 -> reversal direction = +1 (long);
    #                     +1 (up streak) for day 2 -> reversal direction = -1 (short).
    qualifying = pd.DataFrame({"date": [dates[0].date(), dates[1].date(), dates[2].date()],
                                "prior_streak_sign": [-1.0, -1.0, 1.0]})
    atr_by_date = pd.Series({dates[0].date(): 10.0, dates[1].date(): 10.0, dates[2].date(): 10.0})
    trades = build_trades(rth, qualifying, atr_by_date)
    assert len(trades) == 3, f"expected 3 test trades, got {len(trades)}"
    d0 = trades[trades["date"] == dates[0].date()].iloc[0]
    d1 = trades[trades["date"] == dates[1].date()].iloc[0]
    d2 = trades[trades["date"] == dates[2].date()].iloc[0]
    assert d0["direction"] == 1 and d0["exit_reason"] == "stop" and d0["trade_return"] < 0
    assert d1["direction"] == 1 and d1["exit_reason"] == "close" and d1["trade_return"] > 0
    assert d2["direction"] == -1 and d2["exit_reason"] == "stop" and d2["trade_return"] < 0
    print("Self-test passed: entry/stop/close-exit logic (reversal direction) behaves correctly.")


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


def qualifying_subset(rth: pd.DataFrame):
    daily = build_daily_moves(rth)
    panel = build_streak_panel(daily)
    return panel[panel["prior_streak_len"] >= STREAK_THRESHOLD].copy()


def main():
    streak_self_test()
    _self_test()

    print(f"\nDEV BLOCK: {DEV_START} -> {DEV_END}")
    print("Loading RTH-only 1-minute bars and computing daily ATR(20)...")
    dev_rth = build_rth_bars(DEV_START, DEV_END)
    dev_atr = build_daily_atr(dev_rth)
    dev_qualifying = qualifying_subset(dev_rth)
    dev_trades = build_trades(dev_rth, dev_qualifying, dev_atr)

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
        valid_qualifying = qualifying_subset(valid_rth)
        valid_trades_df = build_trades(valid_rth, valid_qualifying, valid_atr)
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
        hypothesis_id="H_BBBBBB_xxxxx_streak_reversal_execution_mnq",
        description="H_XXXXX's own signal (consecutive same-direction-day streak >=3, reversal direction), "
                    "with a genuine executed-trade design: entry at the qualifying day's own 09:30 ET RTH "
                    "open, 1.5x-ATR(20) stop, exit at RTH close. Second execution-layer trial this session, "
                    "on the genuinely independent (from UUUUU/YYYYY/ZZZZZ) signal family. Predicted POSITIVE.",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "atr_window": ATR_WINDOW, "atr_mult": ATR_MULT,
                    "materiality_floor": MATERIALITY_FLOOR, "streak_threshold": STREAK_THRESHOLD},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="same_day_930_to_close",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
