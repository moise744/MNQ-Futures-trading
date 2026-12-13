"""Phase 5 -- Hypothesis XXXXX: consecutive same-direction-day streak
length predicts reversal. Implements EXACTLY the frozen pre-registration
in `reports/PHASE5_HYPOTHESIS_XXXXX_PREREGISTRATION.md`. Nothing here may
be adjusted based on the validation-block result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.streak_length_reversal_evidence_gathering import _self_test, build_daily_moves, build_streak_panel

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
STREAK_THRESHOLD = 3
BLOCK_SIZE = 1
N_BOOTSTRAP = 5000


def run_gate(start: date, end: date, label: str):
    rth = build_rth_bars(start, end)
    daily = build_daily_moves(rth)
    panel = build_streak_panel(daily)
    long_streak = panel[panel["prior_streak_len"] >= STREAK_THRESHOLD]

    res = block_bootstrap_mean(
        long_streak["aligned_move"].tolist(), block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0
    )
    passed = (res.point_estimate < 0) and (res.p_value < 0.05)
    print(f"  n = {len(long_streak)} (long-streak subset, out of {len(panel)} total)")
    print(f"  mean aligned_move = {res.point_estimate:+.4f}pt  "
          f"95% CI [{res.ci_low:+.4f}, {res.ci_high:+.4f}]  p={res.p_value:.4f}")
    print(f"  {label} (mean<0 AND p<0.05): {'PASS' if passed else 'FAIL'}")
    return long_streak, res, passed


def main():
    _self_test()

    print(f"\n{'='*90}\nGATE 1 -- DEV BLOCK (already examined during Discovery)\n{'='*90}")
    dev_long, res_dev, gate1_pass = run_gate(DEV_START, DEV_END, "Gate 1")

    print(f"\n{'='*90}\nGATE 2 -- VALIDATION BLOCK (2024, genuinely blind)\n{'='*90}")
    valid_long, res_valid, gate2_pass = run_gate(VALID_START, VALID_END, "Gate 2")

    print(f"\n{'='*90}\nDECISION: {'SUPPORTED' if (gate1_pass and gate2_pass) else 'NOT SUPPORTED'}\n{'='*90}")

    log_trial(
        hypothesis_id="H_XXXXX_streak_length_reversal_mnq",
        description=(
            "Length of MNQ's own consecutive same-direction-day streak (>=3 days, a fixed a priori "
            "threshold) conditioning next-day reversal -- genuinely distinct from the raw AR(1) daily-return "
            "autocorrelation (single-day sign only) and from H_WWWWW (a within-day VWAP-relative measure, "
            "not a multi-day streak). Year-by-year robustness explicitly checked in Discovery BEFORE "
            "pre-registering, applying the lesson learned from H_WWWWW's own year-breakdown diagnostic (that "
            "signal was almost entirely a 2020 artifact) -- this one is more distributed: 3 of 4 dev years "
            "correctly signed, strongest in 2022, not 2020. "
            f"Gate1(dev,n={len(dev_long)}): mean={res_dev.point_estimate:+.4f} p={res_dev.p_value:.4f}. "
            f"Gate2(validation,n={len(valid_long)}): mean={res_valid.point_estimate:+.4f} "
            f"p={res_valid.p_value:.4f}. "
            f"Decision: {'SUPPORTED' if (gate1_pass and gate2_pass) else 'NOT SUPPORTED'}."
        ),
        phase="phase5",
        fold_or_split="dev_2020_2023_then_validation_2024",
        return_series=list(dev_long["aligned_move"]) + list(valid_long["aligned_move"]),
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
