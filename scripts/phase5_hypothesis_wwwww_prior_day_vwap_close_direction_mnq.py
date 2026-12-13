"""Phase 5 -- Hypothesis WWWWW: prior-day close-vs-own-VWAP predicts
next-day direction (mean reversion). Implements EXACTLY the frozen
pre-registration in
`reports/PHASE5_HYPOTHESIS_WWWWW_PREREGISTRATION.md`. Nothing here may be
adjusted based on the validation-block result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scipy import stats

from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.prior_day_vwap_close_direction_evidence_gathering import (
    _self_test,
    build_daily_close_vs_vwap,
    build_panel,
)

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)


def run_gate(start: date, end: date, label: str):
    rth = build_rth_bars(start, end)
    daily = build_daily_close_vs_vwap(rth)
    panel = build_panel(daily)
    r, p = stats.pearsonr(panel["prior_close_vs_vwap"], panel["rth_move"])
    passed = (r < 0) and (p < 0.05)
    print(f"  n = {len(panel)}")
    print(f"  r={r:+.4f}  p={p:.4f}")
    print(f"  {label} (r<0 AND p<0.05): {'PASS' if passed else 'FAIL'}")
    return panel, r, p, passed


def main():
    _self_test()

    print(f"\n{'='*90}\nGATE 1 -- DEV BLOCK (already examined during Discovery)\n{'='*90}")
    dev_panel, r_dev, p_dev, gate1_pass = run_gate(DEV_START, DEV_END, "Gate 1")

    print(f"\n{'='*90}\nGATE 2 -- VALIDATION BLOCK (2024, genuinely blind)\n{'='*90}")
    valid_panel, r_valid, p_valid, gate2_pass = run_gate(VALID_START, VALID_END, "Gate 2")

    print(f"\n{'='*90}\nDECISION: {'SUPPORTED' if (gate1_pass and gate2_pass) else 'NOT SUPPORTED'}\n{'='*90}")

    log_trial(
        hypothesis_id="H_WWWWW_prior_day_vwap_close_direction_mnq",
        description=(
            "Prior-day RTH close relative to that same day's own RTH-only VWAP (a volume-weighted intraday "
            "'quality of close' measure), lagged one trading day, predicting the NEXT day's own RTH net "
            "move -- a mean-reversion claim (a Discovery-phase honest sign reversal from the original "
            "continuation hypothesis). Genuinely distinct from H_L (same-day, full-session VWAP-deviation "
            "reversion), H_TTT (same-day VWAP-crossing momentum), and H_NN (raw close-to-close gap) -- "
            "checked directly against the raw AR(1) daily-return autocorrelation baseline (r=-0.0645, "
            "p=0.0387) and found to dominate it in a joint regression (AR1 term p=0.365, this term p=0.028 "
            "net of it), confirming genuine incremental information, not a redundant restatement. "
            f"Gate1(dev,n={len(dev_panel)}): r={r_dev:+.4f} p={p_dev:.4f}. "
            f"Gate2(validation,n={len(valid_panel)}): r={r_valid:+.4f} p={p_valid:.4f}. "
            f"Decision: {'SUPPORTED' if (gate1_pass and gate2_pass) else 'NOT SUPPORTED'}."
        ),
        phase="phase5",
        fold_or_split="dev_2020_2023_then_validation_2024",
        return_series=list(dev_panel["rth_move"]) + list(valid_panel["rth_move"]),
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
