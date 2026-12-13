"""Phase 5 -- Hypothesis BBBB: 1-minute round-number-level bounce/
reversal (multiples of 10 index points, reused verbatim from
Hypothesis H7a's own already-established convention), small bar-
derived stop. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_BBBB_PREREGISTRATION.md`. RTH-only,
same-day holding enforced, genuinely sequential from the start. This
is the MNQ track's LAST remaining variant-budget trial. Nothing here
may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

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
ROUND_LEVEL = 10.0  # reused verbatim from Hypothesis H7a's own convention


def build_signals(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index(drop=True)
        n = len(day_bars)
        if n < HOLD_MINUTES + 2:
            continue
        opens = day_bars["open"].to_numpy()
        closes = day_bars["close"].to_numpy()
        highs = day_bars["high"].to_numpy()
        lows = day_bars["low"].to_numpy()

        open_bucket = np.floor(opens / ROUND_LEVEL)
        close_bucket = np.floor(closes / ROUND_LEVEL)

        last_exit_i = -1
        for i in range(0, n):
            if i <= last_exit_i:
                continue
            if i + 1 + HOLD_MINUTES >= n:
                break
            if open_bucket[i] == close_bucket[i]:
                continue  # did not cross a round-number boundary

            moved_up = closes[i] > opens[i]
            if not moved_up and not (closes[i] < opens[i]):
                continue  # flat bar, no directional cross to fade
            direction = -1.0 if moved_up else 1.0  # fade the cross

            entry_i = i + 1
            entry_price = opens[entry_i]
            stop_level = lows[i] if direction > 0 else highs[i]

            # Guard against an adverse gap between the signal bar and the entry bar's own
            # open already placing price past the nominal stop -- taking the trade here
            # would produce a "stop" exit priced ABOVE entry (long) or BELOW entry (short),
            # a nonsensical, mislabeled small profit rather than a real loss. Skip these
            # gap-invalidated setups rather than taking a malformed trade (found and fixed
            # during dry-run testing, before this trial's real run).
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
                         "cross_type": "up_faded_short" if moved_up else "down_faded_long",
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
    print(f"  Up-faded-short/down-faded-long split: "
          f"{(signals['cross_type']=='up_faded_short').sum()} / {(signals['cross_type']=='down_faded_long').sum()}")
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
        print("\nDev gates passed -- proceeding to Gate 3 (validation block)")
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
        hypothesis_id="H_BBBB_1min_round_number_bounce_mnq",
        description="1-minute round-number-level (multiples of 10 index points, reused verbatim from "
                    "Hypothesis H7a's own established convention) bounce/reversal for MNQ -- fades a bar's "
                    "own directional cross of a round-number boundary, bar-derived tight stop. Directly "
                    "operationalizes H7a's own already-replicated MBO finding (round levels attract larger "
                    "resting queues, 4/4 days significant) as a full-power OHLCV dev/validation trial, "
                    "following up on H7c's own inconclusive 4-day MBO-only attempt at this same question. "
                    "Predicted POSITIVE, binary signal, RTH-only, genuinely sequential. LAST MNQ trial (105/105).",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "round_level": ROUND_LEVEL,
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
