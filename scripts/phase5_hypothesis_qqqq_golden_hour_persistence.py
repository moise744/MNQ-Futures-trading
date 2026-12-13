"""Phase 5 -- Hypothesis QQQQ: "Golden Hour" (10:15-11:15 ET) directional
persistence -- a genuinely fresh mechanism class (session-specific,
institutional-flow-driven continuation), not a further extension/price-
geometry variant of the already-explored Bollinger-touch or efficiency-
ratio families. A raw-edge test (RESEARCH_RULES.md 0.2), not yet an entry/
execution construction. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_QQQQ_PREREGISTRATION.md`. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from engine.variant_budget import log_trial

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
WINDOW_START = time(10, 15)
SPLIT_TIME = time(10, 20)
WINDOW_END = time(11, 15)


def build_daily_pairs(start: date, end: date) -> pd.DataFrame:
    minute = load_continuous_front_month(start=start, end=end)
    minute = minute.copy()
    minute["ny_time"] = minute.index.tz_convert("America/New_York").time
    minute["ny_date"] = minute.index.tz_convert("America/New_York").date

    rows = []
    for d, day_bars in minute.groupby("ny_date"):
        day_bars = day_bars.sort_index()
        window = day_bars[(day_bars["ny_time"] >= WINDOW_START) & (day_bars["ny_time"] < WINDOW_END)]
        if window.empty:
            continue
        early = window[window["ny_time"] < SPLIT_TIME]
        late = window[window["ny_time"] >= SPLIT_TIME]
        if early.empty or late.empty:
            continue

        window_open = window["open"].iloc[0]
        early_close = early["close"].iloc[-1]
        late_close = late["close"].iloc[-1]

        early_move = early_close - window_open
        late_move = late_close - early_close
        if early_move == 0:
            continue

        rows.append({"date": d, "early_move": early_move, "late_move": late_move})

    return pd.DataFrame(rows)


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    print(f"Golden Hour window: {WINDOW_START}-{WINDOW_END} ET, early split at {SPLIT_TIME}")
    dev_pairs = build_daily_pairs(DEV_START, DEV_END)
    print(f"  {len(dev_pairs)} qualifying trading days")

    print("\n" + "=" * 70)
    print("GATE 1 -- DEV BLOCK -- correlation(early_move, late_move), predicted POSITIVE")
    print("=" * 70)
    dev_result = block_bootstrap_correlation(
        dev_pairs["early_move"].tolist(), dev_pairs["late_move"].tolist(),
        block_size=5, n_bootstrap=5000, seed=0,
    )
    print(f"  n={dev_result.n_observations}  r={dev_result.point_estimate:+.4f}  "
          f"CI=[{dev_result.ci_low:+.4f}, {dev_result.ci_high:+.4f}]  p={dev_result.p_value:.4f}")

    gate1_significant = dev_result.p_value < 0.05
    gate1_correctly_signed = dev_result.point_estimate > 0
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(positive)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    valid_pairs = None
    gate2_pass = False
    if gate1_pass:
        print("\n" + "=" * 70)
        print("GATE 2 -- VALIDATION BLOCK (2024)")
        print("=" * 70)
        valid_pairs = build_daily_pairs(VALID_START, VALID_END)
        print(f"  {len(valid_pairs)} qualifying trading days")
        valid_result = block_bootstrap_correlation(
            valid_pairs["early_move"].tolist(), valid_pairs["late_move"].tolist(),
            block_size=5, n_bootstrap=5000, seed=0,
        )
        print(f"  n={valid_result.n_observations}  r={valid_result.point_estimate:+.4f}  "
              f"CI=[{valid_result.ci_low:+.4f}, {valid_result.ci_high:+.4f}]  p={valid_result.p_value:.4f}")
        gate2_significant = valid_result.p_value < 0.05
        gate2_correctly_signed = valid_result.point_estimate > 0
        gate2_pass = gate2_significant and gate2_correctly_signed
        print(f"\nGate 2: significant={gate2_significant}, correctly_signed(positive)={gate2_correctly_signed}")
        print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED (raw edge)" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = (dev_pairs["late_move"] * np.sign(dev_pairs["early_move"])).tolist()
    trial = log_trial(
        hypothesis_id="H_QQQQ_golden_hour_persistence_mnq",
        description="Golden Hour (10:15-11:15 ET) directional persistence for MNQ -- a genuinely fresh "
                    "mechanism class (session-specific, institutional-flow-driven continuation), not a "
                    "further extension/price-geometry variant. Raw-edge test (RESEARCH_RULES.md 0.2): correlation "
                    "between the window's own first-5-minute move and its remaining 55-minute move, "
                    "predicted POSITIVE (persistence). Ninth hypothesis under the MNQ Scalping Edge "
                    "Discovery sub-direction (RESEARCH_RULES.md 0.25). An opening-range breakout construction was "
                    "explicitly considered and rejected for this trial, per this project's own standing "
                    "caution (Hypothesis C, already falsified) against re-litigating that specific idea.",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "window_start": str(WINDOW_START),
                    "split_time": str(SPLIT_TIME), "window_end": str(WINDOW_END), "block_size": 5},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=len(dev_pairs) if valid_pairs is None else len(dev_pairs) + len(valid_pairs),
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="golden_hour_55min_direction_adjusted",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
