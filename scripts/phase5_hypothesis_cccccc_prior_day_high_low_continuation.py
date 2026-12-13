"""Phase 5 -- Hypothesis CCCCCC: first touch of the prior trading day's own
RTH high/low predicts CONTINUATION through the level (the corrected sign,
per the Discovery-phase reversal disclosed in
`reports/PHASE5_HYPOTHESIS_CCCCCC_PREREGISTRATION.md`). Implements EXACTLY
the frozen pre-registration. Nothing here may be adjusted based on the
validation-block result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scipy import stats

from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.prior_day_high_low_reversion_evidence_gathering import (
    _self_test, build_daily_levels, find_first_touches,
)

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)


def run_gate(start: date, end: date, label: str):
    rth = build_rth_bars(start, end)
    daily = build_daily_levels(rth)
    touches = find_first_touches(rth, daily)
    n = len(touches)
    if n < 10:
        print(f"  n = {n}: too few touch events to test meaningfully.")
        return touches, None, False

    mean_move = touches["aligned_move"].mean()
    t_stat, p_val = stats.ttest_1samp(touches["aligned_move"], 0)
    # Predicted sign is NEGATIVE (continuation) -- pass requires mean<0 AND p<0.05.
    passed = (mean_move < 0) and (p_val < 0.05)
    print(f"  n = {n}")
    print(f"  mean aligned_move (predicted REJECTION-direction convention) = {mean_move:+.4f}pt  p={p_val:.4f}")
    print(f"  {label} (mean<0 AND p<0.05, i.e. CONTINUATION confirmed): {'PASS' if passed else 'FAIL'}")
    return touches, (mean_move, p_val), passed


def main():
    _self_test()

    print(f"\n{'='*90}\nGATE 1 -- DEV BLOCK (already examined during Discovery)\n{'='*90}")
    dev_touches, dev_stats, gate1_pass = run_gate(DEV_START, DEV_END, "Gate 1")

    valid_touches = None
    gate2_pass = False
    if gate1_pass:
        print(f"\n{'='*90}\nGATE 2 -- VALIDATION BLOCK (2024, genuinely blind)\n{'='*90}")
        valid_touches, valid_stats, gate2_pass = run_gate(VALID_START, VALID_END, "Gate 2")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*90}\nDECISION: {decision}\n{'='*90}")

    dev_series = dev_touches["aligned_move"].tolist() if dev_touches is not None and len(dev_touches) else []
    valid_series = valid_touches["aligned_move"].tolist() if valid_touches is not None and len(valid_touches) else None
    logged_series = valid_series if valid_series is not None else dev_series
    n_bets = len(dev_series) if valid_series is None else len(dev_series) + len(valid_series)

    trial = log_trial(
        hypothesis_id="H_CCCCCC_prior_day_high_low_continuation_mnq",
        description="First touch of the prior trading day's own RTH high or low predicts CONTINUATION "
                    "through the level over a 30-minute forward horizon -- a genuinely new mechanism family "
                    "(no prior hypothesis uses a prior-day-derived reference level), discovered via a "
                    "disclosed Discovery-phase sign reversal (originally predicted rejection, data decisively "
                    "showed continuation instead, p=0.0000 in all 4 dev years independently). Predicted "
                    "NEGATIVE (in the rejection-direction convention).",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "horizon_minutes": 30},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="30_minute",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
