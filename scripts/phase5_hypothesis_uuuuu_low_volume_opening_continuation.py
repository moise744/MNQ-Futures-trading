"""Phase 5 -- Hypothesis UUUUU: low-relative-volume opening move predicts
rest-of-day direction on MNQ -- an empirically-motivated construction
found during Discovery-phase evidence-gathering (the data reversed the
original "high volume confirms" hypothesis). Implements EXACTLY the
frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_UUUUU_PREREGISTRATION.md`. Nothing here may be
adjusted based on the validation-block result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from engine.variant_budget import log_trial
from scripts.opening_volume_confirmed_direction_evidence_gathering import build_panel, _self_test
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_ttttt_rolling_baseline_joint_model import ROLLING_WINDOW, causal_rolling_ratio

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
ALPHA = 0.05


def run_gate(subset: pd.DataFrame, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(subset)}")
    if len(subset) < 30:
        print("  Too few observations to test meaningfully.")
        return None
    r, p_two = stats.pearsonr(subset["opening_move"], subset["rest_move"])
    p_one = p_two / 2 if r > 0 else 1 - p_two / 2
    print(f"  r={r:+.4f}  p(one-tailed, positive)={p_one:.6f}  R²={r**2:.4f}")
    gate_pass = r > 0 and p_one < ALPHA
    print(f"  Gate: {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": r, "p": p_one, "n": len(subset),
            "series": subset["rest_move"].tolist()}


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {DEV_START} -> {VALID_END}...")
    rth = build_rth_bars(DEV_START, VALID_END)
    panel = build_panel(rth)
    panel = panel.sort_values("date").reset_index(drop=True)
    panel["volume_ratio"] = causal_rolling_ratio(panel["opening_volume"], ROLLING_WINDOW)
    panel = panel.dropna(subset=["volume_ratio"]).reset_index(drop=True)
    panel["date_ts"] = pd.to_datetime(panel["date"])

    dev = panel[(panel["date_ts"] >= pd.Timestamp(DEV_START)) & (panel["date_ts"] <= pd.Timestamp(DEV_END))]
    valid = panel[(panel["date_ts"] >= pd.Timestamp(VALID_START)) & (panel["date_ts"] <= pd.Timestamp(VALID_END))]

    # FROZEN dev-block median threshold, applied unchanged to validation.
    dev_median = dev["volume_ratio"].median()
    print(f"\nFrozen (dev-derived) volume_ratio median threshold: {dev_median:.4f}")

    dev_low = dev[dev["volume_ratio"] < dev_median]
    dev_result = run_gate(dev_low, "GATE 1 -- DEV BLOCK, low-relative-volume subset (already examined during Discovery)")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, r>0 AND p<{ALPHA}): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed (as already known from Discovery) -- proceeding to Gate 2 (validation, "
              "GENUINELY BLIND, frozen dev threshold)")
        valid_low = valid[valid["volume_ratio"] < dev_median]
        valid_result = run_gate(valid_low, "GATE 2 -- VALIDATION BLOCK (2024, low-relative-volume subset, "
                                            "genuinely untouched until now)")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, r>0 AND p<{ALPHA}): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = (valid_result["series"] if valid_result else
                      (dev_result["series"] if dev_result else [0.0, 0.0, 0.0]))
    n_bets = (dev_result["n"] if dev_result else 0) + (valid_result["n"] if valid_result else 0)

    log_trial(
        hypothesis_id="H_UUUUU_low_volume_opening_continuation_mnq",
        description="Low-relative-volume opening-30min move predicts rest-of-day direction on MNQ -- an "
                    "empirically-motivated construction found during Discovery (reversed the original "
                    "'high volume confirms' hypothesis: dev-block low-volume subset showed r=+0.15 p=0.0005, "
                    "high-volume subset showed nothing). Reuses Hypothesis TTTTT's own rolling-baseline "
                    "volume-ratio construction. Genuinely distinct from CCCC (single-bar, 20-min baseline) "
                    "and the closed 10-day volume-price-divergence evidence-gathering thread.",
        parameters={"alpha": ALPHA, "rolling_window": ROLLING_WINDOW},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="rest_of_day_move",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
