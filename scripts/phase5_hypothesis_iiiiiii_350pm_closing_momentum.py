"""Phase 5 -- Hypothesis IIIIIII: 3:50 PM ET closing-imbalance-disclosure
momentum persistence. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_IIIIIII_PREREGISTRATION.md`. Nothing here may
be adjusted based on the validation-block result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date

import numpy as np

sys.path.insert(0, __import__("pathlib").Path(__file__).resolve().parent.parent.as_posix())

from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.closing_imbalance_350pm_momentum_evidence_gathering import build_panel, _self_test
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

MATERIALITY_FLOOR = 2.0
BLOCK_SIZE = 5


def run_gates(panel, label: str):
    r_res = block_bootstrap_correlation(
        list(panel["trigger_move"]), list(panel["target_move"]), block_size=BLOCK_SIZE
    )
    aligned = np.sign(panel["trigger_move"]) * panel["target_move"]
    m_res = block_bootstrap_mean(list(aligned), block_size=BLOCK_SIZE)
    print(f"\n{label}: n={len(panel)}")
    print(f"  Gate (correlation): r={r_res.point_estimate:+.4f} p={r_res.p_value:.4f} "
          f"CI=[{r_res.ci_low:+.4f},{r_res.ci_high:+.4f}]")
    print(f"  Gate (materiality): mean={m_res.point_estimate:+.4f}pt p={m_res.p_value:.4f} "
          f"CI=[{m_res.ci_low:+.4f},{m_res.ci_high:+.4f}] win_rate={(aligned > 0).mean():.1%}")
    corr_pass = r_res.point_estimate > 0 and r_res.p_value < 0.05
    mat_pass = m_res.point_estimate >= MATERIALITY_FLOOR and m_res.p_value < 0.05
    print(f"  Correlation gate: {'PASS' if corr_pass else 'FAIL'} | Materiality gate: {'PASS' if mat_pass else 'FAIL'}")
    return corr_pass and mat_pass, r_res, m_res


def main():
    _self_test()

    print("\n=== GATE 1+2: dev block (2020-2023), re-verified via the frozen block-bootstrap rule ===")
    rth_dev = build_rth_bars(date(2020, 1, 1), date(2023, 12, 31))
    panel_dev = build_panel(rth_dev)
    dev_pass, dev_r, dev_m = run_gates(panel_dev, "DEV (2020-2023)")

    print("\n=== GATE 3: validation block (2024), genuinely blind until this run ===")
    rth_val = build_rth_bars(date(2024, 1, 1), date(2024, 12, 31))
    panel_val = build_panel(rth_val)
    val_pass, val_r, val_m = run_gates(panel_val, "VALIDATION (2024)")

    overall = dev_pass and val_pass
    print(f"\n{'='*70}\nOVERALL: {'SUPPORTED' if overall else 'NOT SUPPORTED'}\n{'='*70}")

    log_trial(
        hypothesis_id="H_IIIIIII_350pm_closing_momentum_mnq",
        description="3:50pm ET closing-imbalance-disclosure momentum persistence through RTH close, "
                     "sourced from video_transcripts/ catalog entries 4/6 (ex-NYSE floor broker)",
        parameters={"trigger_window": "15:50-15:52 ET", "target_window": "15:52-16:00 ET",
                     "materiality_floor": MATERIALITY_FLOOR, "block_size": BLOCK_SIZE},
        fold_or_split="dev_2020_2023_val_2024",
        phase="5",
        n_bets=len(panel_dev) + len(panel_val),
        sharpe_ratio=None,
        return_series=list(panel_dev["target_move"]) + list(panel_val["target_move"]),
        return_series_horizon="same_day_1552_to_1600_et",
    )
    print("\nLogged to variant_budget_log.jsonl.")


if __name__ == "__main__":
    main()
