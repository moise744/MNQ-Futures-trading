"""Phase 5 formal test -- Hypothesis MMMMMM (session-level inside-day
containment predicts next session's own breakout-direction continuation).

See reports/PHASE5_HYPOTHESIS_MMMMMM_PREREGISTRATION.md for the full,
frozen mechanism, construction, and decision gates. Detection/construction
logic ported unchanged from
scripts/inside_day_breakout_direction_evidence_gathering.py (already
verified via that script's own synthetic self-test) -- reused, not
re-derived, per RESEARCH_RULES.md 0.11.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.inside_day_breakout_direction_evidence_gathering import (
    _self_test,
    build_daily_ohlc,
    build_panel,
)
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
BLOCK_SIZE = 5


def run_gate(panel: pd.DataFrame, label: str) -> dict:
    values = panel["aligned_move"].tolist()
    result = block_bootstrap_mean(values, block_size=BLOCK_SIZE)
    mean_val = result.point_estimate
    passed = (mean_val > 0) and (abs(mean_val) >= MATERIALITY_FLOOR) and (result.p_value < ALPHA)
    print(f"\n{label}: n={len(values)}  mean_aligned={mean_val:+.4f}pt  "
          f"CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]  p={result.p_value:.4f}  "
          f"win_rate={(panel['aligned_move'] > 0).mean():.1%}  -> {'PASS' if passed else 'FAIL'}")
    return {
        "n": len(values), "mean": mean_val, "p_value": result.p_value,
        "ci_low": result.ci_low, "ci_high": result.ci_high, "passed": passed,
        "return_series": values,
    }


def main():
    _self_test()

    print(f"\n{'='*90}\nGATE 1: Development block ({DEV_START} -> {DEV_END})\n{'='*90}")
    rth_dev = build_rth_bars(DEV_START, DEV_END)
    daily_dev = build_daily_ohlc(rth_dev)
    panel_dev = build_panel(rth_dev, daily_dev)
    panel_dev["year"] = pd.to_datetime(panel_dev["breakout_day"]).dt.year
    assert panel_dev["year"].max() <= 2023, "dev panel leaked into validation block"
    gate1 = run_gate(panel_dev, "Gate 1 (dev 2020-2023)")

    if not gate1["passed"]:
        print("\nGate 1 FAILED -- per the frozen pre-registration, Gate 2 (validation) is NOT examined.")
        overall_supported = False
        gate2 = None
    else:
        print(f"\n{'='*90}\nGATE 2: Validation block ({VALID_START} -> {VALID_END}), genuinely blind\n{'='*90}")
        rth_valid = build_rth_bars(VALID_START, VALID_END)
        daily_valid = build_daily_ohlc(rth_valid)
        panel_valid = build_panel(rth_valid, daily_valid)
        panel_valid["year"] = pd.to_datetime(panel_valid["breakout_day"]).dt.year
        assert panel_valid["year"].min() >= 2024, "validation panel leaked dev-block rows"
        gate2 = run_gate(panel_valid, "Gate 2 (validation 2024)")
        overall_supported = gate1["passed"] and gate2["passed"]

    print(f"\n{'='*90}\nOVERALL: {'SUPPORTED' if overall_supported else 'NOT SUPPORTED'}\n{'='*90}")

    log_trial(
        hypothesis_id="H_MMMMMM_inside_day_breakout_continuation_mnq",
        description=(
            "Session-level 'inside day' containment (today's RTH range fully "
            "within yesterday's) predicts the direction of the FIRST breakout "
            "beyond the combined 2-day range on the following session, and "
            "that direction's continuation for the rest of that session -- "
            "inspired by Kathy Lien seed #262, genuinely distinct from "
            "H_AAAAA's own range-MAGNITUDE persistence finding and from the "
            "already-closed 1-minute-bar inside-bar-breakout candidate."
        ),
        parameters={
            "materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA,
            "block_size": BLOCK_SIZE, "predicted_sign": "positive",
            "gate1_passed": gate1["passed"],
            "gate2_passed": (gate2["passed"] if gate2 else None),
        },
        fold_or_split="2020-2023 development block" if not gate1["passed"] else "2020-2023 dev + 2024 validation",
        phase="5",
        n_bets=gate1["n"] + (gate2["n"] if gate2 else 0),
        sharpe_ratio=None,
        return_series=gate1["return_series"] + (gate2["return_series"] if gate2 else []),
        return_series_horizon="1_trading_day",
    )
    print("\nTrial logged: H_MMMMMM_inside_day_breakout_continuation_mnq")


if __name__ == "__main__":
    main()
