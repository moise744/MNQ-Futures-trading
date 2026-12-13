"""Phase 5 -- Hypothesis JJJJJ: Friday RTH Effect on MNQ. Implements
EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_JJJJJ_PREREGISTRATION.md`, reusing Hypothesis
XX's own already-verified pre-market/RTH decomposition (RESEARCH_RULES.md 0.11),
with a genuine dev/validation split (an improvement over XX's own single
combined-sample test). Nothing here may be adjusted based on the result
(RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_xx_wednesday_rth import decompose

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
WEEKDAY = 4  # Friday


def run_gate(ev: pd.DataFrame, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n Fridays: {len(ev)}")
    if len(ev) < 10:
        print("  Too few events to test meaningfully.")
        return None
    res = block_bootstrap_mean(ev["rth_component"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"  RTH-component mean: {res.point_estimate:+.4f}pt  p={res.p_value:.4f}  "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    gate_pass = res.point_estimate > MATERIALITY_FLOOR and res.p_value < ALPHA
    print(f"  vs floor {MATERIALITY_FLOOR}: {'CLEARS' if res.point_estimate > MATERIALITY_FLOOR else 'short'}  "
          f"Gate: {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "mean": res.point_estimate, "p": res.p_value, "n": len(ev),
            "series": ev["rth_component"].tolist()}


def _self_test():
    """Boundary-case verification: the dev/validation split must correctly partition events by date."""
    synth = pd.DataFrame({"date": pd.to_datetime(["2022-06-03", "2023-12-29", "2024-01-05", "2024-11-08"]),
                          "rth_component": [1.0, 2.0, 3.0, 4.0]})
    dev = synth[synth["date"] <= pd.Timestamp(DEV_END)]
    valid = synth[synth["date"] >= pd.Timestamp(VALID_START)]
    assert len(dev) == 2 and len(valid) == 2, (len(dev), len(valid))
    assert dev["rth_component"].tolist() == [1.0, 2.0], dev["rth_component"].tolist()
    assert valid["rth_component"].tolist() == [3.0, 4.0], valid["rth_component"].tolist()
    print("Self-tests passed.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {DEV_START} -> {VALID_END}...")
    minute = load_continuous_front_month(start=DEV_START, end=VALID_END)
    ev = decompose(minute, weekday=WEEKDAY)
    ev["date"] = pd.to_datetime(ev["date"])
    print(f"Total Friday trading days: {len(ev)}")

    dev_ev = ev[ev["date"] <= pd.Timestamp(DEV_END)]
    valid_ev = ev[ev["date"] >= pd.Timestamp(VALID_START)]

    dev_result = run_gate(dev_ev, "GATE 1 -- DEV BLOCK (2020-2023)")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, mean>{MATERIALITY_FLOOR} AND p<{ALPHA}): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, 2024)")
        valid_result = run_gate(valid_ev, "GATE 2 -- VALIDATION BLOCK (2024)")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, mean>{MATERIALITY_FLOOR} AND p<{ALPHA}): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_result["series"] if valid_result else dev_result["series"]
    n_bets = (dev_result["n"] if dev_result else 0) + (valid_result["n"] if valid_result else 0)

    trial = log_trial(
        hypothesis_id="H_JJJJJ_friday_rth_effect_mnq",
        description="Friday RTH effect (raw, unconditional price action) on MNQ -- Thursday and Friday RTH "
                    "effects have never been tested on MNQ (Monday validated, Wednesday NOT SUPPORTED). "
                    "Reuses Hypothesis XX's own decomposition methodology, with a genuine dev/validation "
                    "split (an improvement over XX's own single combined-sample test).",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA, "weekday": "Friday"},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="friday_rth_component",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
