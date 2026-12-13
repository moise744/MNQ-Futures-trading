"""Phase 5 -- Hypothesis LLLLLLL: NFCI's own week-over-week change
predicts MNQ's own forward RTH range. Implements EXACTLY the frozen
pre-registration in `reports/PHASE5_HYPOTHESIS_LLLLLLL_PREREGISTRATION.md`.
Nothing here may be adjusted based on the validation-block result
(RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.variant_budget import log_trial
from scripts.nfci_forward_range_evidence_gathering import _self_test, build_panel, load_nfci
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
BLOCK_SIZE = 5


def run_gate(nfci_change: pd.Series, start: date, end: date, label: str):
    rth = build_rth_bars(start, end)
    daily_range = build_daily_rth_range(rth)
    panel = build_panel(nfci_change, daily_range)
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 20:
        print("  Too few observations to test meaningfully.")
        return None, panel
    result = block_bootstrap_correlation(panel["nfci"].tolist(), panel["mnq_range"].tolist(), block_size=BLOCK_SIZE)
    print(f"  r = {result.point_estimate:+.4f}  p = {result.p_value:.4f}  "
          f"CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]")
    gate_pass = result.point_estimate > 0 and result.p_value < 0.05
    print(f"  Gate (positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": result.point_estimate, "p": result.p_value, "n": len(panel)}, panel


def main():
    _self_test()

    print("Loading NFCI, computing week-over-week change...")
    nfci = load_nfci()
    nfci_change = nfci.diff().dropna()

    dev_result, dev_panel = run_gate(nfci_change, DEV_START, DEV_END, "GATE 1 -- DEV BLOCK (already examined during Discovery)")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]

    valid_result, valid_panel = None, None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, genuinely blind)")
        valid_result, valid_panel = run_gate(nfci_change, VALID_START, VALID_END, "GATE 2 -- VALIDATION BLOCK (2024)")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    return_series = (dev_panel["mnq_range"].tolist() if valid_panel is None
                      else dev_panel["mnq_range"].tolist() + valid_panel["mnq_range"].tolist())

    log_trial(
        hypothesis_id="H_LLLLLLL_nfci_change_forward_range_mnq",
        description="Chicago Fed National Financial Conditions Index (NFCI), week-over-week change, predicts "
                    "MNQ's own forward RTH range -- a genuinely new predictor/mechanism type (broad financial-"
                    "system stress, not real-economy activity or options-market-specific volatility). Discovery "
                    "found NFCI's own raw LEVEL unstable (sign-flips in 2022) but the week-over-week CHANGE "
                    "genuinely stable (all 4 dev years correctly signed) -- the CHANGE construction is what is "
                    "pre-registered here. "
                    f"Gate1(dev,n={dev_result['n'] if dev_result else 0}): "
                    f"r={dev_result['r']:+.4f} p={dev_result['p']:.4f}. "
                    f"Gate2(validation,n={valid_result['n'] if valid_result else 0}): "
                    f"r={valid_result['r']:+.4f} p={valid_result['p']:.4f}" if valid_result else
                    f"Gate1(dev,n={dev_result['n'] if dev_result else 0}): "
                    f"r={dev_result['r']:+.4f} p={dev_result['p']:.4f}. Gate2 not reached.",
        phase="5",
        fold_or_split="dev_2020_2023_then_validation_2024",
        return_series=return_series,
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
