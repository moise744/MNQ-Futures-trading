"""Phase 5 -- Hypothesis FFFFFF: H_EEEEEE's own signal/entry/stop design
(H_CCCCCC's prior-day-level continuation, 0.5x-ATR(20) stop), with the
hold shortened from 30 minutes to 10 minutes -- isolates the hold-time
variable alone (RESEARCH_RULES.md 0.19), everything else held fixed. Implements
EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_FFFFFF_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_aaaaaa_zzzzz_magnitude_filtered_execution import build_daily_atr
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.prior_day_high_low_reversion_evidence_gathering import (
    _self_test as level_self_test, build_daily_levels, find_first_touches,
)

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 2.0
ATR_WINDOW = 20
ATR_MULT = 0.5  # unchanged from H_EEEEEE
HOLD_MINUTES = 10  # shortened from H_EEEEEE's own 30 -- the ONLY change isolated by this trial


def build_trades(rth: pd.DataFrame, touches: pd.DataFrame, atr_by_date: pd.Series) -> pd.DataFrame:
    """Identical to H_EEEEEE's own build_trades, with HOLD_MINUTES=10
    instead of 30 -- the sole change isolated by this trial."""
    rows = []
    for d, day_touches in touches.groupby("date"):
        atr = atr_by_date.get(d)
        if atr is None or pd.isna(atr) or atr <= 0:
            continue
        day_bars = rth[rth["trading_date"] == d].sort_values("ny_time").reset_index(drop=True)
        day_touches = day_touches.sort_values("touch_bar")

        last_exit_bar = -1
        for _, touch in day_touches.iterrows():
            touch_bar = int(touch["touch_bar"])
            if touch_bar <= last_exit_bar:
                continue
            if touch_bar + HOLD_MINUTES >= len(day_bars):
                continue

            entry_price = touch["touch_price"]
            direction = 1.0 if touch["level_type"] == "resistance" else -1.0
            stop_distance = ATR_MULT * atr
            stop_level = entry_price - stop_distance if direction > 0 else entry_price + stop_distance

            window = day_bars.iloc[touch_bar:touch_bar + HOLD_MINUTES + 1]
            exit_price, exit_reason, exit_bar = None, None, None
            for i, bar in window.iterrows():
                if direction > 0 and bar["low"] <= stop_level:
                    exit_price, exit_reason, exit_bar = stop_level, "stop", i
                    break
                if direction < 0 and bar["high"] >= stop_level:
                    exit_price, exit_reason, exit_bar = stop_level, "stop", i
                    break
            if exit_price is None:
                exit_bar = touch_bar + HOLD_MINUTES
                exit_price, exit_reason = day_bars.iloc[exit_bar]["close"], "time"

            trade_return = direction * (exit_price - entry_price)
            rows.append({"date": d, "level_type": touch["level_type"], "direction": direction,
                         "entry_price": entry_price, "stop_distance": stop_distance,
                         "exit_price": exit_price, "exit_reason": exit_reason, "trade_return": trade_return})
            last_exit_bar = exit_bar

    return pd.DataFrame(rows)


def _self_test():
    """Dedicated self-test exercising THIS script's own build_trades (with
    HOLD_MINUTES=10), run BEFORE any real data is touched (RESEARCH_RULES.md 0.7)."""
    d = date(2024, 1, 2)
    rows = []
    for m in range(9 * 60 + 30, 16 * 60 + 1):
        hh, mm = divmod(m, 60)
        rows.append({"trading_date": d, "ny_time": pd.Timestamp(2024, 1, 2, hh, mm).time(),
                     "open": 100.0, "high": 100.5, "low": 99.5, "close": 100.0})
    day_bars = pd.DataFrame(rows).reset_index(drop=True)
    n = len(day_bars)
    # ATR=10 -> stop_distance = 0.5*10 = 5.0.
    # Bar 10: resistance touch (entry=100, long, stop=95). Price drops hard WITHIN the 10-min window -- stop.
    for i in range(10, min(10 + HOLD_MINUTES + 1, n)):
        if i == 10:
            day_bars.loc[i, ["high", "low", "close"]] = [100.5, 99.5, 100.0]
        else:
            day_bars.loc[i, ["high", "low", "close"]] = [90.5, 89.5, 90.0]
    # Bar 100: support touch (entry=100, short, stop=105). Price stays FLAT -- exits at the 10-min time limit.
    for i in range(100, min(100 + HOLD_MINUTES + 1, n)):
        day_bars.loc[i, ["high", "low", "close"]] = [100.5, 99.5, 100.0]
    # Bar 200: resistance touch (entry=100, long, stop=95). Price stays flat for the first 10 bars (time
    # exit at bar 210), but WOULD have hit a stop-triggering drop shortly after -- confirms the trade
    # correctly exits at the 10-minute mark, not extending to see the later drop.
    for i in range(200, min(200 + HOLD_MINUTES + 1, n)):
        day_bars.loc[i, ["high", "low", "close"]] = [100.5, 99.5, 100.0]
    if 200 + HOLD_MINUTES + 1 < n:
        day_bars.loc[200 + HOLD_MINUTES + 1, ["high", "low", "close"]] = [80.5, 79.5, 80.0]

    touches = pd.DataFrame({"date": [d, d, d], "level_type": ["resistance", "support", "resistance"],
                             "touch_bar": [10, 100, 200], "touch_price": [100.0, 100.0, 100.0]})
    atr_by_date = pd.Series({d: 10.0})
    trades = build_trades(day_bars, touches, atr_by_date)
    assert len(trades) == 3, f"expected 3 test trades, got {len(trades)}"
    assert (trades.iloc[0]["exit_reason"] == "stop" and trades.iloc[0]["trade_return"] < 0)
    assert (trades.iloc[1]["exit_reason"] == "time")
    assert (trades.iloc[2]["exit_reason"] == "time"), "the 3rd trade must exit at +10min, not see the later drop"
    print("Self-test passed: 10-minute hold entry/stop/time-exit logic behaves correctly on synthetic data.")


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


def qualifying_touches(rth: pd.DataFrame):
    daily = build_daily_levels(rth)
    return find_first_touches(rth, daily)


def main():
    level_self_test()
    _self_test()

    print(f"\nDEV BLOCK: {DEV_START} -> {DEV_END}")
    print("Loading RTH-only 1-minute bars and computing daily ATR(20)...")
    dev_rth = build_rth_bars(DEV_START, DEV_END)
    dev_atr = build_daily_atr(dev_rth)
    dev_touches = qualifying_touches(dev_rth)
    dev_trades = build_trades(dev_rth, dev_touches, dev_atr)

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
        valid_touches = qualifying_touches(valid_rth)
        valid_trades_df = build_trades(valid_rth, valid_touches, valid_atr)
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
        hypothesis_id="H_FFFFFF_eeeeee_short_10min_hold_mnq",
        description="H_EEEEEE's own signal/entry/stop design (H_CCCCCC's prior-day-level continuation, "
                    "0.5x-ATR(20) stop), with the hold shortened from 30 minutes to 10 minutes -- isolates "
                    "the hold-time variable alone, everything else held fixed. Predicted POSITIVE.",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "atr_window": ATR_WINDOW, "atr_mult": ATR_MULT,
                    "materiality_floor": MATERIALITY_FLOOR, "hold_minutes": HOLD_MINUTES},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="10_minute_from_touch",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
