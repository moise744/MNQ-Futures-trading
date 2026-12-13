"""Phase 5 -- Hypothesis HHHHHH: H_GGGGGG's own signal (H_CCCCCC's
prior-day-level touch, filtered to CONFIRMED touches), with a genuine
executed-trade design reusing H_FFFFFF's own already-twice-validated
0.5x-ATR(20) stop and 10-minute hold. Implements EXACTLY the frozen
pre-registration in `reports/PHASE5_HYPOTHESIS_HHHHHH_PREREGISTRATION.md`.
Nothing here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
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
ATR_MULT = 0.5    # reused unchanged from H_EEEEEE/H_FFFFFF
HOLD_MINUTES = 10  # reused unchanged from H_FFFFFF


def confirmed_touches(rth: pd.DataFrame, touches: pd.DataFrame) -> pd.DataFrame:
    """Restrict H_CCCCCC's own touch population to CONFIRMED touches
    (overshoot>0 -- the touch bar's own close ends up beyond the level, in
    the continuation direction), reusing H_GGGGGG's own frozen definition,
    while preserving touch_bar/touch_price/level_type/date for entry."""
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
        if overshoot <= 0:
            continue
        rows.append({"date": d, "level_type": touch["level_type"], "touch_bar": touch_bar,
                     "touch_price": touch["touch_price"], "overshoot": overshoot})
    return pd.DataFrame(rows)


def build_trades(rth: pd.DataFrame, touches: pd.DataFrame, atr_by_date: pd.Series) -> pd.DataFrame:
    """Identical construction to H_FFFFFF's own build_trades (0.5xATR
    stop, 10-min hold, same-day overlap-skip) -- reused verbatim, applied
    here to the CONFIRMED-touch-only population instead of the full one."""
    return base_build_trades(rth, touches, atr_by_date)


def _self_test():
    """Confirms the confirmed-touch filter correctly restricts the
    population (mirrors H_GGGGGG's own self-test) AND that the reused
    build_trades logic behaves correctly on this filtered population, run
    BEFORE any real data is touched (RESEARCH_RULES.md 0.7)."""
    d = date(2024, 1, 2)
    rows = []
    for m in range(9 * 60 + 30, 16 * 60 + 1):
        hh, mm = divmod(m, 60)
        rows.append({"trading_date": d, "ny_time": pd.Timestamp(2024, 1, 2, hh, mm).time(),
                     "open": 100.0, "high": 100.5, "low": 99.5, "close": 100.0})
    day_bars = pd.DataFrame(rows).reset_index(drop=True)
    # Bar 10: resistance touch at 100 -- CONFIRMED (closes at 102). Continues up.
    day_bars.loc[10, ["high", "low", "close"]] = [102.5, 99.5, 102.0]
    for i in range(11, 21):
        day_bars.loc[i, ["high", "low", "close"]] = [110.5, 109.5, 110.0]
    # Bar 100: resistance touch at 100 -- UNCONFIRMED (closes back at 99.5) -- must be EXCLUDED.
    day_bars.loc[100, ["high", "low", "close"]] = [100.5, 99.0, 99.5]

    raw_touches = pd.DataFrame({"date": [d, d], "level_type": ["resistance", "resistance"],
                                 "touch_bar": [10, 100], "touch_price": [100.0, 100.0]})
    confirmed = confirmed_touches(day_bars, raw_touches)
    assert len(confirmed) == 1, f"expected exactly 1 confirmed touch, got {len(confirmed)}"
    assert confirmed.iloc[0]["touch_bar"] == 10

    atr_by_date = pd.Series({d: 10.0})
    trades = build_trades(day_bars, confirmed, atr_by_date)
    assert len(trades) == 1
    assert trades.iloc[0]["exit_reason"] == "time" and trades.iloc[0]["trade_return"] > 0
    print("Self-test passed: confirmed-touch filtering + executed-trade logic behave correctly on synthetic data.")


def qualifying_touches(rth: pd.DataFrame):
    daily = build_daily_levels(rth)
    all_touches = find_first_touches(rth, daily)
    return confirmed_touches(rth, all_touches)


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
    dev_rth = build_rth_bars(DEV_START, DEV_END)
    dev_atr = build_daily_atr(dev_rth)
    dev_touches = qualifying_touches(dev_rth)
    dev_trades = build_trades(dev_rth, dev_touches, dev_atr)

    dev_gate = test_block(dev_trades, "GATE 1/2 -- DEV BLOCK")
    gate1_pass = dev_gate is not None and dev_gate.significant_at_05 and dev_gate.point_estimate > 0
    gate2_pass = dev_gate is not None and dev_gate.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev mean, predicted POSITIVE, p<0.05): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev cost floor, {MATERIALITY_FLOOR}pt): {'PASS' if gate2_pass else 'FAIL'}")

    valid_trades = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block, genuinely blind)")
        valid_rth = build_rth_bars(VALID_START, VALID_END)
        valid_atr = build_daily_atr(valid_rth)
        valid_touches = qualifying_touches(valid_rth)
        valid_trades_df = build_trades(valid_rth, valid_touches, valid_atr)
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
        hypothesis_id="H_HHHHHH_gggggg_confirmed_execution_mnq",
        description="H_GGGGGG's own signal (H_CCCCCC's prior-day-level touch, filtered to CONFIRMED "
                    "touches), with a genuine executed-trade design reusing H_FFFFFF's own already-twice-"
                    "validated 0.5x-ATR(20) stop and 10-minute hold (not re-derived for this stronger "
                    "signal). Predicted POSITIVE.",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "atr_window": ATR_WINDOW, "atr_mult": ATR_MULT,
                    "materiality_floor": MATERIALITY_FLOOR, "hold_minutes": HOLD_MINUTES},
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
