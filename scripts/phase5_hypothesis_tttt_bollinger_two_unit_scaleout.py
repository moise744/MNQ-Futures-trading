"""Phase 5 -- Hypothesis TTTT: 1-minute Bollinger Band touch mean-reversion
(XXX's own frozen signal, band, and ATR stop, reused byte-for-byte) with a
TWO-UNIT PARTIAL SCALE-OUT: the position is split into two equal units at
entry -- Unit 1 takes a fixed profit at the band's own rolling midpoint if
reached; Unit 2 holds with the ORIGINAL, UNMOVED 1.5xATR stop for the full
10-minute window, fully exposed to any overshoot. A genuinely different
execution structure from MMMM/NNNN's own single-stop-trail variants
(closed axis) -- this splits the POSITION, it does not move a stop.
Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_TTTT_PREREGISTRATION.md`. RTH-only, same-day
holding enforced, genuinely sequential from the start. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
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
            direction = -1.0 if touch_upper else 1.0
            midpoint = roll_mean[i]

            entry_i = i + 1
            entry_price = opens[entry_i]
            stop_distance = ATR_MULT * atr[i]
            stop_level = entry_price - stop_distance if direction > 0 else entry_price + stop_distance

            if (direction > 0 and entry_price <= stop_level) or (direction < 0 and entry_price >= stop_level):
                continue

            # --- Unit 1: fixed take-profit at the midpoint, else stop, else time ---
            unit1_exit_price, unit1_reason = None, None
            for k in range(entry_i, entry_i + HOLD_MINUTES):
                if direction > 0 and lows[k] <= stop_level:
                    unit1_exit_price, unit1_reason = stop_level, "stop"
                    break
                if direction < 0 and highs[k] >= stop_level:
                    unit1_exit_price, unit1_reason = stop_level, "stop"
                    break
                if direction > 0 and highs[k] >= midpoint:
                    unit1_exit_price, unit1_reason = midpoint, "midpoint_tp"
                    break
                if direction < 0 and lows[k] <= midpoint:
                    unit1_exit_price, unit1_reason = midpoint, "midpoint_tp"
                    break
            if unit1_exit_price is None:
                time_exit_i = entry_i + HOLD_MINUTES - 1
                unit1_exit_price, unit1_reason = closes[time_exit_i], "time"

            # --- Unit 2: original, UNMOVED stop for the full hold, independent of the midpoint event ---
            unit2_exit_price, unit2_reason = None, None
            for k in range(entry_i, entry_i + HOLD_MINUTES):
                if direction > 0 and lows[k] <= stop_level:
                    unit2_exit_price, unit2_reason = stop_level, "stop"
                    break
                if direction < 0 and highs[k] >= stop_level:
                    unit2_exit_price, unit2_reason = stop_level, "stop"
                    break
            if unit2_exit_price is None:
                time_exit_i = entry_i + HOLD_MINUTES - 1
                unit2_exit_price, unit2_reason = closes[time_exit_i], "time"

            unit1_return = direction * (unit1_exit_price - entry_price)
            unit2_return = direction * (unit2_exit_price - entry_price)
            blended_return = 0.5 * unit1_return + 0.5 * unit2_return

            rows.append({"trading_date": d, "signal_bar": i, "direction": direction,
                         "entry_price": entry_price, "unit1_reason": unit1_reason,
                         "unit2_reason": unit2_reason, "unit1_return": unit1_return,
                         "unit2_return": unit2_return, "trade_return": blended_return})
            # Sequential gating uses the LATER of the two units' own exits.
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
    u1_reason_pct = signals["unit1_reason"].value_counts(normalize=True) * 100
    u2_reason_pct = signals["unit2_reason"].value_counts(normalize=True) * 100
    print(f"  Unit 1 exits: " + ", ".join(f"{r}={p:.1f}%" for r, p in u1_reason_pct.items()))
    print(f"  Unit 2 exits: " + ", ".join(f"{r}={p:.1f}%" for r, p in u2_reason_pct.items()))
    print(f"  Mean unit1_return={signals['unit1_return'].mean():+.4f}  mean unit2_return={signals['unit2_return'].mean():+.4f}")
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
        hypothesis_id="H_TTTT_bollinger_1min_two_unit_scaleout_mnq",
        description="1-minute Bollinger Band (20-period, 2 std dev) touch mean-reversion for MNQ, XXX's own "
                    "frozen signal/band/ATR-stop reused byte-for-byte, with a TWO-UNIT partial scale-out: "
                    "Unit 1 exits at a fixed take-profit at the band's own rolling midpoint if reached; "
                    "Unit 2 holds with the ORIGINAL, unmoved 1.5xATR stop for the full hold, independent of "
                    "the midpoint event -- a genuinely different execution structure (splitting the "
                    "position) from MMMM/NNNN's own single-stop-trail variants (closed axis). Twelfth "
                    "hypothesis under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md 0.25). "
                    "Predicted POSITIVE, binary signal, RTH-only, sequential.",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "band_window": BAND_WINDOW, "band_mult": BAND_MULT,
                    "atr_window": ATR_WINDOW, "atr_mult": ATR_MULT, "hold_minutes": HOLD_MINUTES,
                    "materiality_floor": MATERIALITY_FLOOR, "unit_split": 0.5},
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
