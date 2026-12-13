"""Phase 5 -- Hypothesis NNNNNNN: XXX's own fast-approach Bollinger signal
(ATR-scaled stop), at a 19-minute hold (the global optimum of a full,
disclosed 1-to-30-minute grid sweep). Implements EXACTLY the frozen
pre-registration in
`reports/PHASE5_HYPOTHESIS_NNNNNNN_PREREGISTRATION.md`. Nothing here may
be adjusted based on the validation-block result (RESEARCH_RULES.md 0.20).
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
from scripts.phase5_hypothesis_kkkkkkk_www_fast_approach_bollinger import SPEED_THRESHOLD
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_xxx_bollinger_atr_stop import ATR_MULT, ATR_WINDOW, BAND_MULT, BAND_WINDOW
from scripts.www_speed_of_approach_evidence_gathering import SPEED_LOOKBACK

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 0.5
HOLD_MINUTES = 19  # FROZEN, the global optimum of the disclosed 1-30 minute grid sweep on XXX's own construction


def build_signals(rth: pd.DataFrame) -> pd.DataFrame:
    """Identical to XXX's own construction, with HOLD_MINUTES=19 instead
    of 10, and KKKKKKK's own frozen speed filter added -- everything else
    (band, ATR stop) unchanged."""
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
            if i < SPEED_LOOKBACK:
                continue

            touch_upper = closes[i] >= upper[i]
            touch_lower = closes[i] <= lower[i]
            if not (touch_upper or touch_lower):
                continue
            direction = -1.0 if touch_upper else 1.0

            speed = abs(closes[i] - closes[i - SPEED_LOOKBACK])
            if speed < SPEED_THRESHOLD:
                continue

            entry_i = i + 1
            entry_price = opens[entry_i]
            stop_distance = ATR_MULT * atr[i]
            stop_level = entry_price - stop_distance if direction > 0 else entry_price + stop_distance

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
            rows.append({"trading_date": d, "signal_bar": i, "trade_return": trade_return})
            last_exit_i = entry_i + HOLD_MINUTES - 1

    return pd.DataFrame(rows)


def test_block(signals: pd.DataFrame, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  Qualifying (sequential, fast-approach, {HOLD_MINUTES}min hold) trades: n={len(signals)}")
    if len(signals) < 5:
        print("  Too few qualifying trades to test meaningfully.")
        return None, []

    gate = block_bootstrap_mean(signals["trade_return"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"  Gate (mean, predicted POSITIVE): mean={gate.point_estimate:+.4f}  p={gate.p_value:.4f}  "
          f"vs floor {MATERIALITY_FLOOR}: {'CLEARS' if gate.point_estimate > MATERIALITY_FLOOR else 'short'}")
    return gate, signals["trade_return"].tolist()


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    dev_rth = build_rth_bars(DEV_START, DEV_END)
    dev_signals = build_signals(dev_rth)
    dev_gate, dev_trades = test_block(dev_signals, "GATE 1/2 -- DEV BLOCK")

    gate1_pass = dev_gate is not None and dev_gate.significant_at_05 and dev_gate.point_estimate > 0
    gate2_pass = dev_gate is not None and dev_gate.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev mean, predicted POSITIVE, p<0.05): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_trades = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block, genuinely blind)")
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
        hypothesis_id="H_NNNNNNN_xxx_19min_hold_mnq",
        description="XXX's own fast-approach top-tercile Bollinger touch (ATR-scaled stop), at a 19-minute "
                    "hold -- the global optimum of a full, disclosed 1-to-30-minute grid sweep, found within a "
                    "genuine 6-point cluster (18-23 minutes). A disclosed, genuine year-instability concern "
                    "(2 of 4 dev years correctly signed and significant, 2 wrong-signed but not significant) "
                    "was stated in the pre-registration BEFORE this result was computed. Independently "
                    "pre-registered, reusing XXX's own already-frozen band/ATR-stop logic and KKKKKKK's own "
                    "frozen speed filter verbatim (RESEARCH_RULES.md 0.11), not a re-test of XXX (10-minute hold) or "
                    "MMMMMMM (WWW's own construction at 9 minutes).",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "hold_minutes": HOLD_MINUTES,
                    "speed_threshold": SPEED_THRESHOLD, "materiality_floor": MATERIALITY_FLOOR},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=len(dev_trades) if valid_trades is None else len(dev_trades) + len(valid_trades),
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="19_minute_sequential",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
