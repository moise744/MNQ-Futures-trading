"""Phase 5 -- Hypothesis IIIIII: H_CCCCCC's own signal, restricted to the
TOP TERCILE of overshoot magnitude (dev-frozen threshold), with a genuine
executed-trade design reusing H_FFFFFF's own already-twice-validated
0.5x-ATR(20) stop and 10-minute hold. Implements EXACTLY the frozen
pre-registration in
`reports/PHASE5_HYPOTHESIS_IIIIII_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_aaaaaa_zzzzz_magnitude_filtered_execution import build_daily_atr
from scripts.phase5_hypothesis_ffffff_eeeeee_short_10min_hold import build_trades as base_build_trades
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.prior_day_high_low_reversion_evidence_gathering import (
    _self_test as level_self_test, build_daily_levels, find_first_touches,
)

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 2.0
ATR_WINDOW = 20
ATR_MULT = 0.5    # reused unchanged from H_EEEEEE/H_FFFFFF/H_HHHHHH
HOLD_MINUTES = 10  # reused unchanged from H_FFFFFF/H_HHHHHH


def compute_overshoot(rth: pd.DataFrame, touches: pd.DataFrame) -> pd.DataFrame:
    """Compute overshoot for EVERY touch event (confirmed or not),
    preserving touch_bar/touch_price/level_type/date for entry -- the
    tercile threshold is computed over this FULL population, matching the
    pre-registration's own frozen definition (not restricted to confirmed
    touches only, which would be a different, undeclared construction)."""
    rows = []
    for _, touch in touches.iterrows():
        d = touch["date"]
        day_bars = rth[rth["trading_date"] == d].sort_values("ny_time").reset_index(drop=True)
        touch_bar = int(touch["touch_bar"])
        if touch_bar >= len(day_bars):
            continue
        direction = 1.0 if touch["level_type"] == "resistance" else -1.0
        touch_close = day_bars.iloc[touch_bar]["close"]
        overshoot = direction * (touch_close - touch["touch_price"])
        rows.append({"date": d, "level_type": touch["level_type"], "touch_bar": touch_bar,
                     "touch_price": touch["touch_price"], "overshoot": overshoot})
    return pd.DataFrame(rows)


def top_tercile_touches(rth_start: date, rth_end: date, frozen_threshold):
    """Build the top-tercile-overshoot touch population for the given
    window. If frozen_threshold is None, derive it from THIS window's own
    data (used once, for the dev block) and return it for reuse."""
    rth = build_rth_bars(rth_start, rth_end)
    daily = build_daily_levels(rth)
    all_touches = find_first_touches(rth, daily)
    overshoot_df = compute_overshoot(rth, all_touches)
    if frozen_threshold is None:
        frozen_threshold = float(overshoot_df["overshoot"].quantile(2 / 3))
        print(f"  Frozen (dev-derived) top-tercile overshoot threshold: {frozen_threshold:.2f}pt")
    top = overshoot_df[overshoot_df["overshoot"] >= frozen_threshold].copy()
    return rth, top, frozen_threshold


def build_trades(rth: pd.DataFrame, touches: pd.DataFrame, atr_by_date: pd.Series) -> pd.DataFrame:
    """Identical construction to H_FFFFFF's own build_trades (0.5xATR
    stop, 10-min hold, same-day overlap-skip) -- reused verbatim."""
    return base_build_trades(rth, touches, atr_by_date)


def _self_test():
    """Confirms the tercile-threshold-based filter correctly restricts to
    the top overshoot events, run BEFORE any real data is touched
    (RESEARCH_RULES.md 0.7)."""
    d = date(2024, 1, 2)
    rows = []
    for m in range(9 * 60 + 30, 16 * 60 + 1):
        hh, mm = divmod(m, 60)
        rows.append({"trading_date": d, "ny_time": pd.Timestamp(2024, 1, 2, hh, mm).time(),
                     "open": 100.0, "high": 100.5, "low": 99.5, "close": 100.0})
    day_bars = pd.DataFrame(rows).reset_index(drop=True)
    day_bars.loc[10, ["high", "low", "close"]] = [111.0, 99.5, 110.0]   # overshoot=10 (large)
    day_bars.loc[50, ["high", "low", "close"]] = [102.5, 99.5, 102.0]   # overshoot=2 (small)
    day_bars.loc[100, ["high", "low", "close"]] = [106.5, 99.5, 106.0]  # overshoot=6 (medium)

    raw_touches = pd.DataFrame({"date": [d, d, d], "level_type": ["resistance"] * 3,
                                 "touch_bar": [10, 50, 100], "touch_price": [100.0, 100.0, 100.0]})
    overshoot_df = compute_overshoot(day_bars, raw_touches)
    assert len(overshoot_df) == 3
    frozen_threshold = float(overshoot_df["overshoot"].quantile(2 / 3))
    top = overshoot_df[overshoot_df["overshoot"] >= frozen_threshold]
    assert len(top) == 1 and abs(top.iloc[0]["overshoot"] - 10.0) < 1e-9, \
        f"expected only the n=10 overshoot event, got {top['overshoot'].tolist()}"
    print("Self-test passed: top-tercile overshoot threshold filtering behaves correctly on synthetic data.")


def test_block(trades: pd.DataFrame, label: str):
    print(f"\n{'='*80}\n{label}\n{'='*80}")
    print(f"  Qualifying trades: n={len(trades)}")
    if len(trades) < 5:
        print("  Too few qualifying trades to test meaningfully.")
        return None
    gate = block_bootstrap_mean(trades["trade_return"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
    print(f"  mean={gate.point_estimate:+.4f}pt  p={gate.p_value:.4f}  "
          f"vs floor {MATERIALITY_FLOOR}pt: {'CLEARS' if gate.point_estimate > MATERIALITY_FLOOR else 'short'}")
    print(f"  Stop-hit rate: {(trades['exit_reason']=='stop').mean()*100:.1f}%")
    print(f"  Mean stop distance: {trades['stop_distance'].mean():.2f}pt")
    return gate


def main():
    level_self_test()
    _self_test()

    print(f"\nDEV BLOCK: {DEV_START} -> {DEV_END}")
    print("Loading RTH-only 1-minute bars and computing daily ATR(20)...")
    dev_rth, dev_top, frozen_threshold = top_tercile_touches(DEV_START, DEV_END, None)
    dev_atr = build_daily_atr(dev_rth)
    dev_trades = build_trades(dev_rth, dev_top, dev_atr)

    dev_gate = test_block(dev_trades, "GATE 1/2 -- DEV BLOCK")
    gate1_pass = dev_gate is not None and dev_gate.significant_at_05 and dev_gate.point_estimate > 0
    gate2_pass = dev_gate is not None and dev_gate.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev mean, predicted POSITIVE, p<0.05): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev cost floor, {MATERIALITY_FLOOR}pt): {'PASS' if gate2_pass else 'FAIL'}")

    valid_trades = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block, genuinely blind)")
        valid_rth, valid_top, _ = top_tercile_touches(VALID_START, VALID_END, frozen_threshold)
        valid_atr = build_daily_atr(valid_rth)
        valid_trades_df = build_trades(valid_rth, valid_top, valid_atr)
        valid_gate = test_block(valid_trades_df, "GATE 3 -- VALIDATION BLOCK (2024)")
        gate3_pass = valid_gate is not None and valid_gate.significant_at_05 and valid_gate.point_estimate > 0
        print(f"\nGate 3 (validation mean, predicted POSITIVE, p<0.05): {'PASS' if gate3_pass else 'FAIL'}")
        valid_trades = valid_trades_df["trade_return"].tolist() if len(valid_trades_df) else []
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*80}\nDECISION: {decision}\n{'='*80}")

    dev_returns = dev_trades["trade_return"].tolist() if len(dev_trades) else []
    logged_series = valid_trades if valid_trades is not None else dev_returns
    n_bets = len(dev_returns) if valid_trades is None else len(dev_returns) + len(valid_trades)
    trial = log_trial(
        hypothesis_id="H_IIIIII_cccccc_top_tercile_overshoot_execution_mnq",
        description="H_CCCCCC's own signal, restricted to the TOP TERCILE of overshoot magnitude "
                    "(dev-frozen threshold), with a genuine executed-trade design reusing H_FFFFFF's own "
                    "already-twice-validated 0.5x-ATR(20) stop and 10-minute hold. Predicted POSITIVE.",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "atr_window": ATR_WINDOW, "atr_mult": ATR_MULT,
                    "materiality_floor": MATERIALITY_FLOOR, "hold_minutes": HOLD_MINUTES,
                    "frozen_overshoot_threshold": frozen_threshold},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="10_minute_from_touch",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
