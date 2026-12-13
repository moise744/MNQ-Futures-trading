"""Phase 5 -- Hypothesis YYYYY: total early move (overnight gap + opening
window) predicts continuation. Implements EXACTLY the frozen
pre-registration in
`reports/PHASE5_HYPOTHESIS_YYYYY_PREREGISTRATION.md`. Nothing here may be
adjusted based on the validation-block result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date
from scripts.total_early_move_continuation_evidence_gathering import (
    _self_test,
    build_mnq_daily_panel,
    build_overnight_gaps,
    build_panel,
)

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)


def run_gate(rth_start: date, rth_end: date, load_start: date, load_end: date, label: str):
    rth = build_rth_bars(rth_start, rth_end)
    daily = build_mnq_daily_panel(rth)

    full_minute = load_continuous_front_month(start=load_start, end=load_end)
    full_minute = build_corrected_trading_date(full_minute)
    gaps = build_overnight_gaps(full_minute, daily)

    panel = build_panel(daily, gaps)
    r, p = stats.pearsonr(panel["total_early_move"], panel["rest_move"])
    passed = (r > 0) and (p < 0.05)
    print(f"  n = {len(panel)}")
    print(f"  r={r:+.4f}  p={p:.4f}")
    print(f"  {label} (r>0 AND p<0.05): {'PASS' if passed else 'FAIL'}")
    return panel, r, p, passed


def main():
    _self_test()

    print(f"\n{'='*90}\nGATE 1 -- DEV BLOCK (already examined during Discovery)\n{'='*90}")
    dev_panel, r_dev, p_dev, gate1_pass = run_gate(
        DEV_START, DEV_END, DEV_START - pd.Timedelta(days=10), DEV_END, "Gate 1"
    )

    print(f"\n{'='*90}\nGATE 2 -- VALIDATION BLOCK (2024, genuinely blind)\n{'='*90}")
    valid_panel, r_valid, p_valid, gate2_pass = run_gate(
        VALID_START, VALID_END, VALID_START - pd.Timedelta(days=40), VALID_END, "Gate 2"
    )

    print(f"\n{'='*90}\nDECISION: {'SUPPORTED' if (gate1_pass and gate2_pass) else 'NOT SUPPORTED'}\n{'='*90}")

    log_trial(
        hypothesis_id="H_YYYYY_total_early_move_continuation_mnq",
        description=(
            "Total early directional move (overnight gap + opening 30-min window move, combined into one "
            "continuous, full-sample, no-subsetting predictor) -- the informal 'gap-and-go' heuristic, tested "
            "as a genuine statistical claim. Genuinely distinct from H_NN (gap alone, reversion) and H_UUUUU "
            "(opening move alone, volume-subset-conditioned). Discovery-phase year-check found the cleanest "
            "cross-year robustness profile this session's directional search has produced -- ALL 4 dev years "
            "correctly signed, 2020 the WEAKEST not the strongest (the opposite of every other 2020-driven "
            "candidate this session). "
            f"Gate1(dev,n={len(dev_panel)}): r={r_dev:+.4f} p={p_dev:.4f}. "
            f"Gate2(validation,n={len(valid_panel)}): r={r_valid:+.4f} p={p_valid:.4f}. "
            f"Decision: {'SUPPORTED' if (gate1_pass and gate2_pass) else 'NOT SUPPORTED'}."
        ),
        phase="phase5",
        fold_or_split="dev_2020_2023_then_validation_2024",
        return_series=list(dev_panel["rest_move"]) + list(valid_panel["rest_move"]),
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
