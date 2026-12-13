"""Phase 5 -- Hypothesis MMMM: 1-minute Bollinger Band touch mean-reversion
(XXX's own frozen signal, band, and ATR stop, reused byte-for-byte) with a
PARTIAL-PROFIT trail: once price reaches the band's own rolling midpoint
during the hold, the stop moves not to breakeven (LLLL) but to a small
positive offset beyond breakeven (25% of the entry-to-midpoint distance),
directly motivated by LLLL's own disclosed breakeven_stop bucket (7.9% of
trades) contributing exactly zero to the mean. Implements EXACTLY the
frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_MMMM_PREREGISTRATION.md`. Isolates the TRAIL-
LEVEL variable alone -- signal, band, original stop, trigger event, and
maximum hold window are all identical to LLLL. RTH-only, same-day holding
enforced, genuinely sequential from the start. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20). First trial under the
newly-raised (115->135) MNQ variant budget.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 0.5
HOLD_MINUTES = 10
BAND_WINDOW = 20
BAND_MULT = 2.0
ATR_WINDOW = 20
ATR_MULT = 1.5
PARTIAL_PROFIT_FRACTION = 0.25  # of the (unsigned) entry-to-midpoint distance, in the favorable direction


def build_signals(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index(drop=True)
        n = len(day_bars)
        if n < max(BAND_WINDOW, ATR_WINDOW) + HOLD_MINUTES + 2:
            continue
        opens = day_bars["open"].to_numpy()
        closes = day_bars["close"].to_numpy()
        highs = day_bars["high"].to_numpy()
        lows = day_bars["low"].to_numpy()
        ranges = day_bars["range"].to_numpy()

        roll_mean = pd.Series(closes).rolling(BAND_WINDOW).mean().to_numpy()
        roll_std = pd.Series(closes).rolling(BAND_WINDOW).std().to_numpy()
        upper = roll_mean + BAND_MULT * roll_std
        lower = roll_mean - BAND_MULT * roll_std
        atr = pd.Series(ranges).rolling(ATR_WINDOW).mean().to_numpy()

        last_exit_i = -1
        for i in range(max(BAND_WINDOW, ATR_WINDOW), n):
            if i <= last_exit_i:
                continue
            if i + 1 + HOLD_MINUTES >= n:
                break
            if np.isnan(upper[i]) or np.isnan(lower[i]) or np.isnan(atr[i]) or atr[i] <= 0:
                continue

            touch_upper = closes[i] >= upper[i]
            touch_lower = closes[i] <= lower[i]
            if not (touch_upper or touch_lower):
                continue
            direction = -1.0 if touch_upper else 1.0  # fade
            midpoint = roll_mean[i]

            entry_i = i + 1
            entry_price = opens[entry_i]
            original_stop_distance = ATR_MULT * atr[i]
            original_stop = (entry_price - original_stop_distance if direction > 0
                              else entry_price + original_stop_distance)

            entry_to_midpoint_distance = abs(midpoint - entry_price)
            partial_profit_offset = PARTIAL_PROFIT_FRACTION * entry_to_midpoint_distance
            trail_level = (entry_price + partial_profit_offset if direction > 0
                            else entry_price - partial_profit_offset)

            current_stop = original_stop
            trail_triggered = False
            exit_price, exit_reason = None, None
            for k in range(entry_i, entry_i + HOLD_MINUTES):
                # Priority order per bar, fixed in advance:
                # (1) current stop (original, or the partial-profit trail once triggered) hit -> exit there.
                if direction > 0 and lows[k] <= current_stop:
                    exit_price = current_stop
                    exit_reason = "trail_stop" if trail_triggered else "stop"
                    break
                if direction < 0 and highs[k] >= current_stop:
                    exit_price = current_stop
                    exit_reason = "trail_stop" if trail_triggered else "stop"
                    break
                # (2) midpoint reached and trail not yet triggered -> move stop to partial-profit level.
                if not trail_triggered:
                    if direction > 0 and highs[k] >= midpoint:
                        current_stop = trail_level
                        trail_triggered = True
                    elif direction < 0 and lows[k] <= midpoint:
                        current_stop = trail_level
                        trail_triggered = True
            if exit_price is None:
                time_exit_i = entry_i + HOLD_MINUTES - 1
                exit_price = closes[time_exit_i]
                exit_reason = "time_trail_armed" if trail_triggered else "time"

            trade_return = direction * (exit_price - entry_price)
            rows.append({"trading_date": d, "signal_bar": i, "direction": direction,
                         "touch": "upper" if touch_upper else "lower",
                         "entry_price": entry_price, "exit_price": exit_price,
                         "original_stop_distance": original_stop_distance, "midpoint": midpoint,
                         "trail_triggered": trail_triggered,
                         "exit_reason": exit_reason, "trade_return": trade_return})
            last_exit_i = entry_i + HOLD_MINUTES - 1

    return pd.DataFrame(rows)


def test_block(signals: pd.DataFrame, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  Qualifying (sequential) trades: n={len(signals)}")
    if len(signals) < 5:
        print("  Too few qualifying trades to test meaningfully.")
        return None, []

    gate = block_bootstrap_mean(signals["trade_return"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate (mean, predicted POSITIVE): mean={gate.point_estimate:+.4f}  p={gate.p_value:.4f}  "
          f"vs floor {MATERIALITY_FLOOR}: {'CLEARS' if gate.point_estimate > MATERIALITY_FLOOR else 'short'}")
    reason_pct = signals["exit_reason"].value_counts(normalize=True) * 100
    print(f"  Exit reasons: " + ", ".join(f"{r}={p:.1f}%" for r, p in reason_pct.items()))
    print(f"  Trail-triggered rate: {signals['trail_triggered'].mean()*100:.1f}%")
    return gate, signals["trade_return"].tolist()


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    print("Loading RTH-only 1-minute bars...")
    dev_rth = build_rth_bars(DEV_START, DEV_END)
    print("Building signals...")
    dev_signals = build_signals(dev_rth)

    dev_gate, dev_trades = test_block(dev_signals, "GATE 1/2 -- DEV BLOCK")

    gate1_pass = dev_gate is not None and dev_gate.significant_at_05 and dev_gate.point_estimate > 0
    gate2_pass = dev_gate is not None and dev_gate.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev mean, predicted POSITIVE, p<0.05): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_trades = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block, 2024)")
        valid_rth = build_rth_bars(VALID_START, VALID_END)
        valid_signals = build_signals(valid_rth)
        valid_gate, valid_trades = test_block(valid_signals, "GATE 3 -- VALIDATION BLOCK (2024)")
        gate3_pass = valid_gate is not None and valid_gate.significant_at_05 and valid_gate.point_estimate > 0
        print(f"\nGate 3 (validation mean, predicted POSITIVE, p<0.05): {'PASS' if gate3_pass else 'FAIL'}")
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_trades if valid_trades is not None else dev_trades
    trial = log_trial(
        hypothesis_id="H_MMMM_bollinger_1min_partial_profit_trail_mnq",
        description="1-minute Bollinger Band (20-period, 2 std dev) touch mean-reversion for MNQ, XXX's own "
                    "frozen signal/band/ATR-stop reused byte-for-byte, with a PARTIAL-PROFIT trail (25% of "
                    "the entry-to-midpoint distance, not exact breakeven) once the band's own rolling "
                    "midpoint is reached -- directly motivated by LLLL's own disclosed breakeven_stop bucket "
                    "(7.9% of trades) contributing exactly zero to the mean. Fourth hypothesis under the MNQ "
                    "Scalping Edge Discovery sub-direction (RESEARCH_RULES.md 0.25), first trial under the newly-"
                    "raised (115->135) budget. Predicted POSITIVE, binary signal, RTH-only, sequential.",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "band_window": BAND_WINDOW, "band_mult": BAND_MULT,
                    "atr_window": ATR_WINDOW, "atr_mult": ATR_MULT, "hold_minutes": HOLD_MINUTES,
                    "materiality_floor": MATERIALITY_FLOOR, "partial_profit_fraction": PARTIAL_PROFIT_FRACTION},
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
