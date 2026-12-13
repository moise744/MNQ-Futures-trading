"""Phase 5 -- Hypothesis OOOO: efficiency-ratio extension reversion. A
genuinely fresh entry signal, not a further refinement of the Bollinger-
touch construction (WWW/XXX/KKKK/LLLL/MMMM/NNNN) -- pivots to a new base
mechanism per the owner's own explicit "extensive research, keep finding
edges" mandate, after Hypothesis NNNN's own result explicitly closed the
trail-parameter-search axis on that prior signal. Implements EXACTLY the
frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_OOOO_PREREGISTRATION.md`. RTH-only, same-day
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
ER_WINDOW = 20
ER_PERCENTILE = 0.90


def compute_daily_er(day_bars: pd.DataFrame) -> tuple[np.ndarray, np.ndarray]:
    """Returns (efficiency_ratio, net_displacement) arrays, causal (no lookahead),
    NaN for the first ER_WINDOW bars of the day."""
    closes = day_bars["close"].to_numpy()
    n = len(closes)
    er = np.full(n, np.nan)
    net_disp = np.full(n, np.nan)
    abs_diffs = np.abs(np.diff(closes))  # abs_diffs[k] = |close[k+1] - close[k]|
    for i in range(ER_WINDOW, n):
        window_sum_abs_diff = abs_diffs[i - ER_WINDOW:i].sum()
        displacement = closes[i] - closes[i - ER_WINDOW]
        if window_sum_abs_diff > 0:
            er[i] = abs(displacement) / window_sum_abs_diff
        net_disp[i] = displacement
    return er, net_disp


def discover_threshold(rth: pd.DataFrame) -> float:
    all_er = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index(drop=True)
        if len(day_bars) < ER_WINDOW + HOLD_MINUTES + 2:
            continue
        er, _ = compute_daily_er(day_bars)
        valid = er[~np.isnan(er)]
        all_er.append(valid)
    all_er = np.concatenate(all_er) if all_er else np.array([])
    return float(np.quantile(all_er, ER_PERCENTILE))


def build_signals(rth: pd.DataFrame, threshold: float) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index(drop=True)
        n = len(day_bars)
        if n < ER_WINDOW + HOLD_MINUTES + 2:
            continue
        opens = day_bars["open"].to_numpy()
        closes = day_bars["close"].to_numpy()
        highs = day_bars["high"].to_numpy()
        lows = day_bars["low"].to_numpy()

        er, net_disp = compute_daily_er(day_bars)

        last_exit_i = -1
        for i in range(ER_WINDOW, n):
            if i <= last_exit_i:
                continue
            if i + 1 + HOLD_MINUTES >= n:
                break
            if np.isnan(er[i]) or np.isnan(er[i - 1]):
                continue
            # First-crossing only: previous bar below threshold, current bar at/above it.
            if not (er[i] >= threshold and er[i - 1] < threshold):
                continue
            if net_disp[i] == 0:
                continue

            direction = -1.0 if net_disp[i] > 0 else 1.0  # fade the efficient run's own direction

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
                         "er": er[i], "net_disp": net_disp[i],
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
    return gate, signals["trade_return"].tolist()


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    print("Loading RTH-only 1-minute bars...")
    dev_rth = build_rth_bars(DEV_START, DEV_END)
    print("Discovering dev-block efficiency-ratio threshold...")
    threshold = discover_threshold(dev_rth)
    print(f"Frozen 90th-percentile efficiency-ratio threshold (dev block): {threshold:.4f}")

    print("Building signals...")
    dev_signals = build_signals(dev_rth, threshold)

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
        valid_signals = build_signals(valid_rth, threshold)
        valid_gate, valid_trades = test_block(valid_signals, "GATE 3 -- VALIDATION BLOCK (2024)")
        gate3_pass = valid_gate is not None and valid_gate.significant_at_05 and valid_gate.point_estimate > 0
        print(f"\nGate 3 (validation mean, predicted POSITIVE, p<0.05): {'PASS' if gate3_pass else 'FAIL'}")
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_trades if valid_trades is not None else dev_trades
    trial = log_trial(
        hypothesis_id="H_OOOO_efficiency_ratio_reversion_mnq",
        description="Efficiency-ratio (Kaufman-style, net displacement / sum of abs bar-to-bar diffs, "
                    "20-bar rolling window) extension reversion for MNQ -- a genuinely fresh entry signal, "
                    "not a refinement of the Bollinger-touch construction (WWW/XXX/KKKK/LLLL/MMMM/NNNN). "
                    "Signal = first crossing above the dev-frozen 90th-percentile ER threshold; predicted "
                    "reversion against the run's own net-displacement direction; bar-based stop (signal "
                    "bar's own opposite extreme); 10-minute hold. Sixth hypothesis under the MNQ Scalping "
                    "Edge Discovery sub-direction (RESEARCH_RULES.md 0.25), the first non-Bollinger signal tested "
                    "under the raised budget. RTH-only, genuinely sequential.",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "er_window": ER_WINDOW, "er_percentile": ER_PERCENTILE,
                    "frozen_er_threshold": threshold, "hold_minutes": HOLD_MINUTES,
                    "materiality_floor": MATERIALITY_FLOOR},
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
