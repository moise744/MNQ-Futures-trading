"""Phase 5 formal test -- Hypothesis KKKKKK (opening gap continuation, realistic entry).

Pre-registered in full BEFORE this script is run --
see reports/PHASE5_HYPOTHESIS_KKKKKK_PREREGISTRATION.md. Directly motivated by
reports/PHASE10_FFFFFF_REPLAY_VALIDATION_AND_OVERNIGHT_GAP_CORRECTION.md's own
finding that H_FFFFFF's edge is overwhelmingly an overnight-gap artifact not
realistically tradable under its own theoretical-level-entry assumption --
this hypothesis tests the SAME underlying gap-continuation idea with a
genuinely different, realistic entry (the actual RTH open price).
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.prior_day_high_low_reversion_evidence_gathering import build_daily_levels

DEV_START, DEV_END = date(2020, 1, 1), date(2023, 12, 31)
VALID_START, VALID_END = date(2024, 1, 1), date(2024, 12, 31)
HOLD_MINUTES = 10
MATERIALITY_FLOOR = 2.0


def build_panel(rth: pd.DataFrame, daily: pd.DataFrame) -> pd.DataFrame:
    """One row per qualifying trading day (rth_open beyond prior_high or
    prior_low), with the realistic-entry aligned forward move."""
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        if d not in daily.index:
            continue
        prior_high = daily.loc[d, "prior_high"]
        prior_low = daily.loc[d, "prior_low"]
        if pd.isna(prior_high) or pd.isna(prior_low):
            continue
        day_bars = day_bars.sort_values("ny_time").reset_index(drop=True)
        if len(day_bars) < HOLD_MINUTES + 1:
            continue
        rth_open = day_bars.iloc[0]["open"]

        if rth_open > prior_high:
            direction = 1.0
        elif rth_open < prior_low:
            direction = -1.0
        else:
            continue  # no qualifying gap this day

        target_bar = day_bars.iloc[HOLD_MINUTES]
        forward_move = target_bar["close"] - rth_open
        aligned_move = direction * forward_move
        rows.append({"date": d, "direction": direction, "rth_open": rth_open, "aligned_move": aligned_move})
    return pd.DataFrame(rows)


def _self_test():
    """Synthetic boundary case: one gap-up-through-resistance day (should
    show a POSITIVE aligned move on continuation) and one ordinary day with
    NO qualifying gap (should be excluded entirely)."""
    rth_rows = []
    daily_rows = []

    # Day 1 (the "prior day"): RTH high=102, low=98.
    d0 = date(2024, 1, 2)
    for m in range(9 * 60 + 30, 16 * 60 + 1, 30):
        hh, mm = divmod(m, 60)
        rth_rows.append({"trading_date": d0, "ny_time": time(hh, mm), "open": 100.0,
                         "high": 102.0, "low": 98.0, "close": 100.0})

    # Day 2: gaps up to open at 105 (beyond day 1's own high of 102), then
    # continues up to 115 by minute 10 -- a genuine continuation.
    d1 = date(2024, 1, 3)
    t0 = 9 * 60 + 30
    for m in range(11):
        hh, mm = divmod(t0 + m, 60)
        price = 105.0 + m  # 105 -> 115 over 10 minutes
        rth_rows.append({"trading_date": d1, "ny_time": time(hh, mm), "open": price,
                         "high": price + 0.5, "low": price - 0.5, "close": price})

    # Day 3: opens well inside day 2's own range (no qualifying gap) -- excluded.
    d2 = date(2024, 1, 4)
    for m in range(11):
        hh, mm = divmod(t0 + m, 60)
        rth_rows.append({"trading_date": d2, "ny_time": time(hh, mm), "open": 110.0,
                         "high": 111.0, "low": 109.0, "close": 110.0})

    rth = pd.DataFrame(rth_rows)
    daily = pd.DataFrame({
        "high": [102.0, 115.0],
        "low": [98.0, 104.5],
        "prior_high": [np.nan, 102.0],
        "prior_low": [np.nan, 98.0],
    }, index=pd.Index([d0, d1], name="trading_date"))
    # d2's own prior day is d1 -- add it via the same build_daily_levels-style shift.
    daily.loc[d2] = {"high": 111.0, "low": 109.0, "prior_high": 115.0, "prior_low": 104.5}

    panel = build_panel(rth, daily)
    assert len(panel) == 1, f"expected exactly 1 qualifying day, got {len(panel)}\n{panel}"
    row = panel.iloc[0]
    assert row["date"] == d1, row["date"]
    assert row["direction"] == 1.0, row["direction"]
    assert abs(row["aligned_move"] - 10.0) < 1e-9, row["aligned_move"]  # 115-105=10
    print("Self-test passed: qualifying gap-up day correctly identified and measured; non-qualifying day correctly excluded.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {DEV_START} -> {DEV_END} (dev block)...")
    rth_dev = build_rth_bars(DEV_START, DEV_END)
    daily_dev = build_daily_levels(rth_dev)
    panel_dev = build_panel(rth_dev, daily_dev)
    print(f"  n = {len(panel_dev)} qualifying (gap-through-level) days out of {rth_dev['trading_date'].nunique()} total")

    print(f"\n{'='*90}\nGATE 1 (dev)\n{'='*90}")
    t1, p1 = stats.ttest_1samp(panel_dev["aligned_move"], 0)
    mean1 = panel_dev["aligned_move"].mean()
    gate1_pass = (mean1 > 0) and (p1 < 0.05)
    print(f"  mean={mean1:+.4f}pt  p={p1:.4f}  n={len(panel_dev)}  -> {'PASS' if gate1_pass else 'FAIL'}")

    print(f"\n{'='*90}\nGATE 2 (dev materiality)\n{'='*90}")
    gate2_pass = mean1 >= MATERIALITY_FLOOR
    print(f"  mean={mean1:+.4f}pt  floor={MATERIALITY_FLOOR}pt  -> {'PASS' if gate2_pass else 'FAIL'}")

    print(f"\nLoading MNQ 1-minute RTH bars {VALID_START} -> {VALID_END} (validation block, genuinely blind)...")
    rth_valid = build_rth_bars(VALID_START, VALID_END)
    daily_valid = build_daily_levels(rth_valid)
    panel_valid = build_panel(rth_valid, daily_valid)
    print(f"  n = {len(panel_valid)} qualifying days")

    print(f"\n{'='*90}\nGATE 3 (validation 2024, genuinely blind)\n{'='*90}")
    t3, p3 = stats.ttest_1samp(panel_valid["aligned_move"], 0)
    mean3 = panel_valid["aligned_move"].mean()
    gate3_pass = (mean3 > 0) and (p3 < 0.05)
    print(f"  mean={mean3:+.4f}pt  p={p3:.4f}  n={len(panel_valid)}  -> {'PASS' if gate3_pass else 'FAIL'}")

    overall = gate1_pass and gate2_pass and gate3_pass
    print(f"\n{'='*90}\nOVERALL DISPOSITION: {'★ SUPPORTED ★' if overall else 'NOT SUPPORTED'}\n{'='*90}")

    print(f"\nDirection breakdown (dev): {panel_dev['direction'].value_counts().to_dict()}")
    print(f"Direction breakdown (validation): {panel_valid['direction'].value_counts().to_dict()}")
    for label, grp in [("dev", panel_dev), ("validation", panel_valid)]:
        for d_val, d_grp in grp.groupby("direction"):
            side = "long (gap up)" if d_val > 0 else "short (gap down)"
            t, p = stats.ttest_1samp(d_grp["aligned_move"], 0)
            print(f"  {label} {side}: n={len(d_grp)}  mean={d_grp['aligned_move'].mean():+.4f}pt  p={p:.4f}")

    panel_all = pd.concat([panel_dev.assign(window="dev"), panel_valid.assign(window="validation")], ignore_index=True)

    log_trial(
        hypothesis_id="H_KKKKKK_opening_gap_continuation_mnq",
        description=(
            "Opening gap continuation: RTH open beyond the prior day's own RTH high/low predicts "
            "continuation over the next 10 minutes, entered REALISTICALLY at the actual RTH open price "
            "(not the theoretical level) -- directly motivated by the FFFFFF overnight-gap correction "
            "(PHASE10_FFFFFF_REPLAY_VALIDATION_AND_OVERNIGHT_GAP_CORRECTION.md), genuinely distinct from "
            "the already-closed Hypothesis NN (any gap, reversion, 60-min horizon). Predicted POSITIVE. "
            f"Gate1(dev)={'PASS' if gate1_pass else 'FAIL'} mean={mean1:+.4f}pt p={p1:.4f}; "
            f"Gate2(materiality)={'PASS' if gate2_pass else 'FAIL'}; "
            f"Gate3(validation)={'PASS' if gate3_pass else 'FAIL'} mean={mean3:+.4f}pt p={p3:.4f}. "
            f"Overall: {'SUPPORTED' if overall else 'NOT SUPPORTED'}."
        ),
        parameters={
            "dev_start": str(DEV_START), "dev_end": str(DEV_END),
            "valid_start": str(VALID_START), "valid_end": str(VALID_END),
            "hold_minutes": HOLD_MINUTES, "materiality_floor": MATERIALITY_FLOOR,
            "entry": "realistic_rth_open",
        },
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=len(panel_all),
        sharpe_ratio=None,
        return_series=panel_all["aligned_move"].tolist(),
        return_series_horizon="10_minute_from_realistic_open",
    )
    print("\nLogged to reports/variant_budget_log.jsonl as H_KKKKKK_opening_gap_continuation_mnq.")


if __name__ == "__main__":
    main()
