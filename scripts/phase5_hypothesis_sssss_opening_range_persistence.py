"""Phase 5 -- Hypothesis SSSSS: opening 30-minute range predicts rest-of-
day range, a within-day (intraday) volatility-persistence signal,
genuinely incremental over VIX (verified during Discovery-phase evidence-
gathering). Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_SSSSS_PREREGISTRATION.md`. Nothing here may be
adjusted based on the validation-block result (RESEARCH_RULES.md 0.20) -- the dev
gate was already examined during Discovery (disclosed explicitly in the
pre-registration), the validation gate below is genuinely blind.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from engine.variant_budget import log_trial
from scripts.intraday_early_range_persistence_evidence_gathering import build_panel, _self_test
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
ALPHA = 0.05


def run_gate(panel: pd.DataFrame, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 10:
        print("  Too few observations to test meaningfully.")
        return None
    r, p_two = stats.pearsonr(panel["opening_range"], panel["rest_range"])
    p_one = p_two / 2 if r > 0 else 1 - p_two / 2
    print(f"  r={r:+.4f}  p(one-tailed, positive)={p_one:.6f}  R²={r**2:.4f}")
    gate_pass = r > 0 and p_one < ALPHA
    print(f"  Gate: {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": r, "p": p_one, "n": len(panel),
            "series": panel["rest_range"].tolist()}


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {DEV_START} -> {VALID_END}...")
    rth = build_rth_bars(DEV_START, VALID_END)
    panel = build_panel(rth)
    panel["date_ts"] = pd.to_datetime(panel["date"])

    dev_panel = panel[(panel["date_ts"] >= pd.Timestamp(DEV_START)) & (panel["date_ts"] <= pd.Timestamp(DEV_END))]
    valid_panel = panel[(panel["date_ts"] >= pd.Timestamp(VALID_START)) & (panel["date_ts"] <= pd.Timestamp(VALID_END))]

    dev_result = run_gate(dev_panel, "GATE 1 -- DEV BLOCK (2020-2023, already examined during Discovery)")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, r>0 AND p<{ALPHA}): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed (as already known from Discovery) -- proceeding to Gate 2 (validation, "
              "GENUINELY BLIND)")
        valid_result = run_gate(valid_panel, "GATE 2 -- VALIDATION BLOCK (2024, genuinely untouched until now)")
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
        hypothesis_id="H_SSSSS_opening_range_intraday_persistence_mnq",
        description="Opening 30-minute realized range predicts rest-of-day realized range on MNQ -- a "
                    "within-day (intraday) volatility-persistence signal, genuinely incremental over "
                    "Hypothesis XXXX's own VIX-based forecast (verified via joint regression during "
                    "Discovery-phase evidence-gathering before this pre-registration). Distinct from "
                    "Hypothesis AAAAA's own day-to-day (inter-day) persistence finding.",
        parameters={"alpha": ALPHA, "opening_window_minutes": 30},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="rest_of_day_range",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
