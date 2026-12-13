"""Phase 5 -- Hypothesis TTT: decisive session-VWAP cross momentum, with
VWAP itself (frozen at signal time) as a small, natural stop. Implements
EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_TTT_PREREGISTRATION.md`. RTH-only signal
generation, same-day holding, genuinely sequential from the start.
Nothing here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.session_vwap import session_cumulative_vwap
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 0.5
RTH_START = time(9, 30)
RTH_END = time(16, 0)
HOLD_MINUTES = 10


def build_signals(start: date, end: date) -> pd.DataFrame:
    minute = load_continuous_front_month(start=start, end=end)
    minute = minute.copy()
    minute["vwap"] = session_cumulative_vwap(minute["high"], minute["low"], minute["close"], minute["volume"])
    m = build_corrected_trading_date(minute)
    m["side"] = np.sign(m["close"] - m["vwap"])
    m["prior_side"] = m.groupby("trading_date")["side"].shift(1)
    m["is_rth"] = (m["ny_time"] >= RTH_START) & (m["ny_time"] < RTH_END)

    rows = []
    for d, day_bars in m.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index(drop=True)
        n = len(day_bars)
        opens = day_bars["open"].to_numpy()
        closes = day_bars["close"].to_numpy()
        highs = day_bars["high"].to_numpy()
        lows = day_bars["low"].to_numpy()
        vwaps = day_bars["vwap"].to_numpy()
        side = day_bars["side"].to_numpy()
        prior_side = day_bars["prior_side"].to_numpy()
        is_rth = day_bars["is_rth"].to_numpy()

        last_exit_i = -1
        for i in range(1, n):
            if i <= last_exit_i:
                continue
            if not is_rth[i]:
                continue
            if np.isnan(prior_side[i]) or prior_side[i] == 0 or side[i] == 0:
                continue
            if side[i] == prior_side[i]:
                continue  # no cross
            if i + 1 + HOLD_MINUTES >= n:
                continue  # not enough room left in the full session array at all
            entry_i_check = i + 1
            if not np.all(is_rth[entry_i_check:entry_i_check + HOLD_MINUTES]):
                continue  # holding window would extend past RTH close -- reject, don't hold past RTH

            direction = side[i]  # +1 = crossed up (now above VWAP), -1 = crossed down
            cross_magnitude = abs(closes[i] - vwaps[i])
            entry_i = i + 1
            entry_price = opens[entry_i]
            stop_level = vwaps[i]  # frozen at the cross bar's own VWAP value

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
            rows.append({"trading_date": d, "signal_bar": i, "cross_magnitude": cross_magnitude,
                         "direction": direction, "entry_price": entry_price, "exit_price": exit_price,
                         "exit_reason": exit_reason, "trade_return": trade_return})
            last_exit_i = entry_i + HOLD_MINUTES - 1

    return pd.DataFrame(rows)


def test_block(signals: pd.DataFrame, threshold: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    subset = signals[signals["cross_magnitude"] >= threshold].reset_index(drop=True)
    print(f"  Qualifying (sequential) trades: n={len(subset)} (of {len(signals)} total cross events), threshold={threshold:.3f}")
    if len(subset) < 5:
        print("  Too few qualifying trades to test meaningfully.")
        return None, None, []

    corr = block_bootstrap_correlation(subset["cross_magnitude"].tolist(), subset["trade_return"].tolist(),
                                        block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate 1 correlation (cross_magnitude vs. trade_return): r={corr.point_estimate:+.4f}  p={corr.p_value:.4f}")

    gate2 = block_bootstrap_mean(subset["trade_return"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate 2 (n={len(subset)}): mean={gate2.point_estimate:+.4f}  p={gate2.p_value:.4f}  "
          f"vs floor {MATERIALITY_FLOOR}: {'CLEARS' if gate2.point_estimate > MATERIALITY_FLOOR else 'short'}")
    print(f"  Stop-hit rate: {(subset['exit_reason']=='stop').mean()*100:.1f}%")
    return corr, gate2, subset["trade_return"].tolist()


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    print("Loading data and building VWAP-cross signals (this may take a while)...")
    dev_signals = build_signals(DEV_START, DEV_END)
    print(f"Total qualifying cross events generated (dev): {len(dev_signals)}")

    threshold = dev_signals["cross_magnitude"].quantile(0.75)
    print(f"Frozen top-quartile cross_magnitude threshold (dev block): {threshold:.4f}")

    dev_corr, dev_gate2, dev_trades = test_block(dev_signals, threshold, "GATE 1/2 -- DEV BLOCK")

    gate1_pass = dev_corr is not None and dev_corr.significant_at_05 and dev_corr.point_estimate > 0
    gate2_pass = dev_gate2 is not None and dev_gate2.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev correlation, predicted POSITIVE): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev sequential cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_trades = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block, frozen threshold)")
        valid_signals = build_signals(VALID_START, VALID_END)
        valid_corr, valid_gate2, valid_trades = test_block(valid_signals, threshold, "GATE 3 -- VALIDATION BLOCK (2024)")
        gate3_pass = valid_corr is not None and valid_corr.significant_at_05 and valid_corr.point_estimate > 0
        print(f"\nGate 3 (validation correlation, predicted POSITIVE): {'PASS' if gate3_pass else 'FAIL'}")
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_trades if valid_trades is not None else dev_trades
    trial = log_trial(
        hypothesis_id="H_TTT_vwap_cross_momentum_mnq",
        description="Decisive session-VWAP cross momentum for MNQ, with VWAP itself (frozen at signal time) "
                    "as a small natural stop -- predicted POSITIVE correlation (continuation away from VWAP "
                    "after a decisive cross), RTH-only, genuinely sequential from the start. Complementary, "
                    "opposite-direction test to the already-falsified Hypothesis L (VWAP-deviation reversion).",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "frozen_threshold": float(threshold),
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
