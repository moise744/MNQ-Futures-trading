"""Phase 5 -- Hypothesis AAAA: 1-minute Bollinger/ATR-stop reversion
(Hypothesis XXX's own already-frozen construction, byte-identical),
conditioned on a high-realized-volatility regime filter. Implements
EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_AAAA_PREREGISTRATION.md`. The volatility-
regime methodology (20-day causal rolling std of daily close changes,
lagged 1 day) is reused verbatim from
`phase6_hypothesis_s_volatility_regime.py`. The median threshold is
frozen from dev-block-only data and applied unchanged to validation.
Nothing here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, timedelta

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_xxx_bollinger_atr_stop import build_signals

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
VALID_BUFFER_START = date(2023, 11, 1)  # ensures >=20 trading days of trailing vol history before 2024-01-01
MATERIALITY_FLOOR = 0.5
VOL_WINDOW = 20  # trading days, reused verbatim from H_S's own volatility-regime convention


def compute_causal_vol_by_day(rth: pd.DataFrame) -> pd.Series:
    """Daily close (last RTH bar of each session) -> causal, 1-day-lagged
    20-day rolling realized volatility, matching H_S's own established
    methodology exactly."""
    daily_close = rth.groupby("trading_date")["close"].last().sort_index()
    daily_changes = daily_close.diff()
    realized_vol = daily_changes.rolling(VOL_WINDOW).std()
    causal_vol = realized_vol.shift(1)
    return causal_vol


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    print("Loading RTH-only 1-minute bars (dev)...")
    dev_rth = build_rth_bars(DEV_START, DEV_END)
    print("Rebuilding XXX's own already-frozen signal set (dev)...")
    dev_signals = build_signals(dev_rth)

    print("Computing causal realized-volatility regime (dev)...")
    dev_causal_vol = compute_causal_vol_by_day(dev_rth)
    freeze_median = dev_causal_vol.dropna().median()
    print(f"  Frozen dev-block median causal vol: {freeze_median:.4f}")

    dev_high_vol_days = set(dev_causal_vol[dev_causal_vol >= freeze_median].index)
    dev_filtered = dev_signals[dev_signals["trading_date"].isin(dev_high_vol_days)].copy()
    print(f"  Dev qualifying trades before filter: {len(dev_signals)}; after high-vol-regime filter: {len(dev_filtered)}")

    dev_gate, dev_trades = test_block(dev_filtered, "GATE 1/2 -- DEV BLOCK (high-vol-regime subset)")

    gate1_pass = dev_gate is not None and dev_gate.significant_at_05 and dev_gate.point_estimate > 0
    gate2_pass = dev_gate is not None and dev_gate.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev mean, predicted POSITIVE, p<0.05): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_trades = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block)")
        print("Loading RTH-only 1-minute bars (validation, with pre-2024 buffer for trailing vol)...")
        valid_rth_extended = build_rth_bars(VALID_BUFFER_START, VALID_END)
        valid_signals_extended = build_signals(valid_rth_extended)
        valid_causal_vol = compute_causal_vol_by_day(valid_rth_extended)

        # Apply the SAME frozen dev-block median threshold -- not re-computed on validation data.
        valid_high_vol_days = set(valid_causal_vol[valid_causal_vol >= freeze_median].index)
        valid_signals = valid_signals_extended[
            (valid_signals_extended["trading_date"] >= VALID_START) &
            (valid_signals_extended["trading_date"] <= VALID_END)
        ].copy()
        valid_filtered = valid_signals[valid_signals["trading_date"].isin(valid_high_vol_days)].copy()
        print(f"  Validation (2024) qualifying trades before filter: {len(valid_signals)}; "
              f"after frozen high-vol-regime filter: {len(valid_filtered)}")

        valid_gate, valid_trades = test_block(valid_filtered, "GATE 3 -- VALIDATION BLOCK (2024, frozen filter)")
        gate3_pass = valid_gate is not None and valid_gate.significant_at_05 and valid_gate.point_estimate > 0
        print(f"\nGate 3 (validation mean, predicted POSITIVE, p<0.05): {'PASS' if gate3_pass else 'FAIL'}")
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_trades if valid_trades is not None else dev_trades
    trial = log_trial(
        hypothesis_id="H_AAAA_bollinger_1min_atr_vol_regime_mnq",
        description="1-minute Bollinger Band (20-period, 2 std dev) touch mean-reversion with 1.5x-ATR(20) "
                    "stop (Hypothesis XXX's own already-frozen construction, byte-identical), conditioned on "
                    "a high-realized-volatility regime filter (20-day causal rolling std of daily close "
                    "changes, lagged 1 day, median-split threshold frozen from dev-block-only data, reused "
                    "verbatim from H_S's own volatility-regime methodology). Motivated by a budget-free CPCV/"
                    "year-breakdown diagnostic showing XXX's own near-miss result concentrated almost entirely "
                    "in 2022 (a high-realized-vol year). Predicted POSITIVE, RTH-only, genuinely sequential.",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "vol_window": VOL_WINDOW,
                    "frozen_median_causal_vol": float(freeze_median),
                    "materiality_floor": MATERIALITY_FLOOR},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=len(dev_trades) if valid_trades is None else len(dev_trades) + len(valid_trades),
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="10_minute_sequential",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


def test_block(signals: pd.DataFrame, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  Qualifying (sequential, regime-filtered) trades: n={len(signals)}")
    if len(signals) < 5:
        print("  Too few qualifying trades to test meaningfully.")
        return None, []

    gate = block_bootstrap_mean(signals["trade_return"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate (mean, predicted POSITIVE): mean={gate.point_estimate:+.4f}  p={gate.p_value:.4f}  "
          f"vs floor {MATERIALITY_FLOOR}: {'CLEARS' if gate.point_estimate > MATERIALITY_FLOOR else 'short'}")
    print(f"  Stop-hit rate: {(signals['exit_reason']=='stop').mean()*100:.1f}%")
    return gate, signals["trade_return"].tolist()


if __name__ == "__main__":
    main()
