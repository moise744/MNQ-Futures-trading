"""Phase 5 -- Hypothesis GGGG: lunch-hour (12:00-13:00 ET) thrust-bar
continuation. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_GGGG_PREREGISTRATION.md`. Mirrors Hypothesis
SSS's own actual two-stage construction precisely (build a candidate
trade for every qualifying-window bar first, with sequential exclusion
applied across ALL candidates; filter to the top-decile range_ratio
threshold only at test time) -- restricted to the lunch-hour session
segment. The entry-gap guard is reused verbatim from Hypothesis
BBBB/CCCC/DDDD/EEEE/FFFF's own already-fixed construction. Nothing
here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 0.5
TRAILING_WINDOW = 20
HOLD_MINUTES = 10
LUNCH_START = time(12, 0)
LUNCH_END = time(13, 0)


def build_signals(rth: pd.DataFrame) -> pd.DataFrame:
    """One row per qualifying-window (lunch-hour) candidate bar with entry/exit
    already resolved, same-day only, genuinely sequential (non-overlapping)
    selection -- mirrors SSS's own build_signals structure exactly, restricted
    to the lunch-hour window and filtered to a threshold only at test time."""
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index(drop=True)
        n = len(day_bars)
        if n < TRAILING_WINDOW + HOLD_MINUTES + 2:
            continue
        ranges = day_bars["range"].to_numpy()
        opens = day_bars["open"].to_numpy()
        closes = day_bars["close"].to_numpy()
        highs = day_bars["high"].to_numpy()
        lows = day_bars["low"].to_numpy()
        ny_time = day_bars["ny_time"].to_numpy()

        trailing_avg = pd.Series(ranges).rolling(TRAILING_WINDOW).mean().shift(1).to_numpy()

        last_exit_i = -1
        for i in range(TRAILING_WINDOW, n):
            if i <= last_exit_i:
                continue
            if i + 1 + HOLD_MINUTES >= n:
                break
            if not (LUNCH_START <= ny_time[i] < LUNCH_END):
                continue
            if np.isnan(trailing_avg[i]) or trailing_avg[i] <= 0:
                continue
            range_ratio = ranges[i] / trailing_avg[i]
            direction = np.sign(closes[i] - opens[i])
            if direction == 0:
                continue

            entry_i = i + 1
            entry_price = opens[entry_i]
            stop_level = lows[i] if direction > 0 else highs[i]

            # Gap guard, reused verbatim from Hypothesis BBBB/CCCC/DDDD/EEEE/FFFF's own already-fixed
            # construction.
            if (direction > 0 and entry_price <= stop_level) or (direction < 0 and entry_price >= stop_level):
                continue

            exit_price, exit_reason = None, None
            for k in range(entry_i, entry_i + HOLD_MINUTES):
                if direction > 0 and lows[k] <= stop_level:
                    exit_price, exit_reason = stop_level, "stop"
                    break
                if direction < 0 and highs[k] >= stop_level:
                    exit_price, exit_reason = stop_level, "stop"
                    break
            if exit_price is None:
                time_exit_i = entry_i + HOLD_MINUTES - 1
                exit_price, exit_reason = closes[time_exit_i], "time"

            trade_return = direction * (exit_price - entry_price)
            rows.append({"trading_date": d, "signal_bar": i, "range_ratio": range_ratio,
                         "direction": direction, "entry_price": entry_price, "exit_price": exit_price,
                         "exit_reason": exit_reason, "trade_return": trade_return})
            last_exit_i = entry_i + HOLD_MINUTES - 1

    return pd.DataFrame(rows)


def test_block(signals: pd.DataFrame, threshold: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    if signals.empty:
        print("  No lunch-hour candidates at all.")
        return None, None, []
    subset = signals[signals["range_ratio"] >= threshold].reset_index(drop=True)
    print(f"  Qualifying (sequential) trades: n={len(subset)} (of {len(signals)} lunch-hour candidates), "
          f"threshold={threshold:.3f}")
    if len(subset) < 5:
        print("  Too few qualifying trades to test meaningfully.")
        return None, None, []

    corr = block_bootstrap_correlation(subset["range_ratio"].tolist(), subset["trade_return"].tolist(),
                                        block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate 1 correlation (range_ratio vs. trade_return): r={corr.point_estimate:+.4f}  p={corr.p_value:.4f}")

    gate2 = block_bootstrap_mean(subset["trade_return"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate 2 (mean, n={len(subset)}): mean={gate2.point_estimate:+.4f}  p={gate2.p_value:.4f}  "
          f"vs floor {MATERIALITY_FLOOR}: {'CLEARS' if gate2.point_estimate > MATERIALITY_FLOOR else 'short'}")
    print(f"  Stop-hit rate: {(subset['exit_reason']=='stop').mean()*100:.1f}%")
    return corr, gate2, subset["trade_return"].tolist()


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    print("Loading RTH-only 1-minute bars...")
    dev_rth = build_rth_bars(DEV_START, DEV_END)
    print("Building signals (lunch-hour candidates only)...")
    dev_signals = build_signals(dev_rth)
    print(f"Total lunch-hour candidate signals generated (dev): {len(dev_signals)}")

    threshold = dev_signals["range_ratio"].quantile(0.90)
    print(f"Frozen top-decile range_ratio threshold, computed from lunch-hour candidates only (dev): "
          f"{threshold:.4f}")

    dev_corr, dev_gate2, dev_trades = test_block(dev_signals, threshold, "GATE 1/2 -- DEV BLOCK")

    gate1_pass = dev_corr is not None and dev_corr.significant_at_05 and dev_corr.point_estimate > 0
    gate2_pass = dev_gate2 is not None and dev_gate2.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev correlation, predicted POSITIVE): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev sequential cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_trades = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block, frozen threshold)")
        valid_rth = build_rth_bars(VALID_START, VALID_END)
        valid_signals = build_signals(valid_rth)
        valid_corr, valid_gate2, valid_trades = test_block(valid_signals, threshold, "GATE 3 -- VALIDATION BLOCK (2024)")
        gate3_pass = valid_corr is not None and valid_corr.significant_at_05 and valid_corr.point_estimate > 0
        print(f"\nGate 3 (validation correlation, predicted POSITIVE): {'PASS' if gate3_pass else 'FAIL'}")
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_trades if valid_trades is not None else dev_trades
    trial = log_trial(
        hypothesis_id="H_GGGG_lunch_hour_thrust_bar_mnq",
        description="Lunch-hour (12:00-13:00 ET) thrust-bar continuation for MNQ -- Hypothesis SSS's own "
                    "two-stage signal construction mirrored precisely (build every lunch-hour candidate bar "
                    "sequentially, filter to top-decile range_ratio at test time), restricted to the "
                    "lunch-hour session segment. A legitimate new variant (0.19) motivated by thin lunch-hour "
                    "liquidity making a genuine thrust bar rarer and more informative, not chosen to rescue "
                    "SSS's own exact-zero full-session null.",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "trailing_window": TRAILING_WINDOW,
                    "hold_minutes": HOLD_MINUTES, "materiality_floor": MATERIALITY_FLOOR,
                    "lunch_start": str(LUNCH_START), "lunch_end": str(LUNCH_END),
                    "frozen_threshold": float(threshold)},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=len(dev_trades) if valid_trades is None else len(dev_trades) + len(valid_trades),
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="10_minute_sequential",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
