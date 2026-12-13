"""Phase 5 -- Hypothesis DDDD: 1-minute new-extreme-on-weak-volume
reversal ("failed breakout" divergence). Implements EXACTLY the frozen
pre-registration in `reports/PHASE5_HYPOTHESIS_DDDD_PREREGISTRATION.md`.
RTH-only, same-day holding enforced, genuinely sequential from the
start. The entry-gap guard is reused verbatim from Hypothesis BBBB/
CCCC's own already-fixed construction. Nothing here may be adjusted
based on the result (RESEARCH_RULES.md 0.20).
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
EXTREME_WINDOW = 20
VOL_WINDOW = 20
VOL_MULT = 0.8  # weak-volume ("unconfirmed") threshold -- mirror-opposite convention of CCCC's 1.5x


def build_signals(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index(drop=True)
        n = len(day_bars)
        if n < max(EXTREME_WINDOW, VOL_WINDOW) + HOLD_MINUTES + 2:
            continue
        opens = day_bars["open"].to_numpy()
        closes = day_bars["close"].to_numpy()
        highs = day_bars["high"].to_numpy()
        lows = day_bars["low"].to_numpy()
        volumes = day_bars["volume"].to_numpy()

        rolling_max_high = pd.Series(highs).rolling(EXTREME_WINDOW).max().to_numpy()
        rolling_min_low = pd.Series(lows).rolling(EXTREME_WINDOW).min().to_numpy()
        trailing_avg_vol = pd.Series(volumes).rolling(VOL_WINDOW).mean().shift(1).to_numpy()

        last_exit_i = -1
        for i in range(max(EXTREME_WINDOW, VOL_WINDOW), n):
            if i <= last_exit_i:
                continue
            if i + 1 + HOLD_MINUTES >= n:
                break
            if np.isnan(trailing_avg_vol[i]) or trailing_avg_vol[i] <= 0:
                continue
            if np.isnan(rolling_max_high[i]) or np.isnan(rolling_min_low[i]):
                continue
            weak_volume = volumes[i] <= VOL_MULT * trailing_avg_vol[i]
            if not weak_volume:
                continue

            new_high = highs[i] >= rolling_max_high[i]
            new_low = lows[i] <= rolling_min_low[i]
            if not (new_high or new_low):
                continue
            # If a bar is (rarely) simultaneously a new high and new low on a thin window,
            # skip -- ambiguous which side to fade.
            if new_high and new_low:
                continue
            direction = -1.0 if new_high else 1.0  # fade the failed breakout

            entry_i = i + 1
            entry_price = opens[entry_i]
            stop_level = highs[i] if direction < 0 else lows[i]

            # Gap guard, reused verbatim from Hypothesis BBBB/CCCC's own already-fixed construction.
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
                         "extreme_type": "new_high_faded_short" if new_high else "new_low_faded_long",
                         "volume_ratio": volumes[i] / trailing_avg_vol[i],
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
    print(f"  Mean volume ratio: {signals['volume_ratio'].mean():.2f}x")
    print(f"  New-high-faded-short/new-low-faded-long split: "
          f"{(signals['extreme_type']=='new_high_faded_short').sum()} / "
          f"{(signals['extreme_type']=='new_low_faded_long').sum()}")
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
        hypothesis_id="H_DDDD_1min_weak_volume_extreme_reversal_mnq",
        description="1-minute new-20-min-extreme-on-weak-volume reversal (failed breakout divergence) for "
                    "MNQ -- genuinely new, blind construction, not a sign-flip of VVV/YYY/CCCC. New rolling "
                    "high/low with volume <=0.8x trailing average (weak/unconfirmed), fade direction. "
                    "Bar-derived tight stop, RTH-only, genuinely sequential, gap-guard reused from BBBB/CCCC.",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "extreme_window": EXTREME_WINDOW, "vol_window": VOL_WINDOW,
                    "vol_mult": VOL_MULT, "hold_minutes": HOLD_MINUTES, "materiality_floor": MATERIALITY_FLOOR},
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
