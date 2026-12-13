"""Phase 5 -- Hypothesis UUUU: asymmetric slope-acceleration momentum. A
genuinely fresh mechanism class -- deliberately NOT mirrored between long
and short setups, unlike every prior construction tested in this family.
Uptrend + decelerating momentum predicts continuation (a natural pause,
"staircase"); downtrend + accelerating momentum predicts continuation (an
active panic/selling cascade, "elevator shaft"). Implements EXACTLY the
frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_UUUU_PREREGISTRATION.md`. RTH-only, same-day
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
TREND_WINDOW = 10
HALF_WINDOW = 5


def build_signals(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index(drop=True)
        n = len(day_bars)
        if n < TREND_WINDOW + HOLD_MINUTES + 2:
            continue
        opens = day_bars["open"].to_numpy()
        closes = day_bars["close"].to_numpy()
        highs = day_bars["high"].to_numpy()
        lows = day_bars["low"].to_numpy()

        last_exit_i = -1
        for i in range(TREND_WINDOW, n):
            if i <= last_exit_i:
                continue
            if i + 1 + HOLD_MINUTES >= n:
                break

            net_disp = closes[i] - closes[i - TREND_WINDOW]
            trend_sign = np.sign(net_disp)
            if trend_sign == 0:
                continue

            first_half_move = closes[i - HALF_WINDOW] - closes[i - TREND_WINDOW]
            second_half_move = closes[i] - closes[i - HALF_WINDOW]
            accelerating = abs(second_half_move) > abs(first_half_move)
            decelerating = abs(second_half_move) < abs(first_half_move)

            qualifies = (trend_sign > 0 and decelerating) or (trend_sign < 0 and accelerating)
            if not qualifies:
                continue

            direction = trend_sign  # predicted continuation, same sign as the established trend

            entry_i = i + 1
            entry_price = opens[entry_i]
            stop_level = lows[i] if direction > 0 else highs[i]  # signal bar's own opposite extreme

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
            rows.append({"trading_date": d, "signal_bar": i, "direction": direction,
                         "trend_sign": trend_sign, "accelerating": accelerating,
                         "entry_price": entry_price, "exit_price": exit_price,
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
    print(f"  Stop-hit rate: {(signals['exit_reason']=='stop').mean()*100:.1f}%")
    print(f"  Uptrend/decelerating count: {((signals['trend_sign']>0)).sum()}, "
          f"Downtrend/accelerating count: {((signals['trend_sign']<0)).sum()}")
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
        hypothesis_id="H_UUUU_asymmetric_slope_acceleration_mnq",
        description="Asymmetric slope-acceleration momentum for MNQ -- a genuinely fresh mechanism class, "
                    "deliberately NOT mirrored between long and short setups. Uptrend+decelerating "
                    "momentum (a natural pause, 'staircase') and downtrend+accelerating momentum (an "
                    "active panic cascade, 'elevator shaft') both predict continuation, via structurally "
                    "different qualifying conditions per direction. Sourced from the Kathy Lien Research "
                    "Foundation corpus's own explicitly-flagged 'most theoretically distinct' construction, "
                    "built as an original, independently-specified rule. Thirteenth hypothesis under the "
                    "MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md 0.25), per the owner's own "
                    "explicit direction this round to pursue genuinely new mechanisms only (no further "
                    "LLLL execution variants, no MBO). RTH-only, genuinely sequential.",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "trend_window": TREND_WINDOW, "half_window": HALF_WINDOW,
                    "hold_minutes": HOLD_MINUTES, "materiality_floor": MATERIALITY_FLOOR},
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
