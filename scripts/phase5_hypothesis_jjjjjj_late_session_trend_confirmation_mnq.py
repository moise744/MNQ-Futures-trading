"""Phase 5 formal test -- Hypothesis JJJJJJ (late-session trend confirmation).

Pre-registered in full BEFORE this script examines the validation block --
see reports/PHASE5_HYPOTHESIS_JJJJJJ_PREREGISTRATION.md. Gate 1's dev-block
figure was already observed during Discovery (RESEARCH_RULES.md 0.20's explicit
allowance); Gate 2 (materiality) and Gate 3 (validation) are computed here
for the first time, on the frozen construction -- nothing is re-derived
from validation data.

Construction reused byte-for-byte from
scripts/late_session_trend_confirmation_evidence_gathering.py (build_panel),
which already carries a passing synthetic self-test -- rerun here for
consistency, unchanged.
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.variant_budget import log_trial
from scripts.late_session_trend_confirmation_evidence_gathering import (
    build_panel,
    _self_test,
)
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

DEV_START, DEV_END = date(2020, 1, 1), date(2023, 12, 31)
VALID_START, VALID_END = date(2024, 1, 1), date(2024, 12, 31)
MATERIALITY_FLOOR = 2.0


def gate2_materiality(panel: pd.DataFrame) -> tuple[float, float, int]:
    """Top-tercile-by-|morning_move| trend-aligned last-hour move: mean, p, n."""
    panel = panel.copy()
    panel["abs_morning"] = panel["morning_move"].abs()
    terciles = pd.qcut(panel["abs_morning"], 3, labels=["small", "medium", "large"])
    top = panel[terciles == "large"]
    aligned = np.sign(top["morning_move"]) * top["last_hour_move"]
    t, p = stats.ttest_1samp(aligned, 0)
    return aligned.mean(), p, len(top)


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {DEV_START} -> {DEV_END} (dev block)...")
    rth_dev = build_rth_bars(DEV_START, DEV_END)
    panel_dev = build_panel(rth_dev)
    print(f"  n = {len(panel_dev)} dev-block trading days")

    print(f"\n{'='*90}\nGATE 1 (dev, already observed during Discovery per RESEARCH_RULES.md 0.20)\n{'='*90}")
    r1, p1 = stats.pearsonr(panel_dev["morning_move"], panel_dev["last_hour_move"])
    gate1_pass = (r1 > 0) and (p1 < 0.05)
    print(f"  corr={r1:+.4f}  p={p1:.4f}  n={len(panel_dev)}  -> {'PASS' if gate1_pass else 'FAIL'}")

    print(f"\n{'='*90}\nGATE 2 (dev, top-tercile-|morning_move| economic materiality, computed fresh)\n{'='*90}")
    mean2, p2, n2 = gate2_materiality(panel_dev)
    gate2_pass = (mean2 >= MATERIALITY_FLOOR) and (p2 < 0.05)
    print(f"  mean aligned last_hour_move={mean2:+.4f}pt  p={p2:.4f}  n={n2}  floor={MATERIALITY_FLOOR}pt  -> {'PASS' if gate2_pass else 'FAIL'}")

    print(f"\nLoading MNQ 1-minute RTH bars {VALID_START} -> {VALID_END} (validation block, genuinely blind)...")
    rth_valid = build_rth_bars(VALID_START, VALID_END)
    panel_valid = build_panel(rth_valid)
    print(f"  n = {len(panel_valid)} validation-block trading days")

    print(f"\n{'='*90}\nGATE 3 (validation 2024, genuinely blind)\n{'='*90}")
    r3, p3 = stats.pearsonr(panel_valid["morning_move"], panel_valid["last_hour_move"])
    gate3_pass = (r3 > 0) and (p3 < 0.05)
    print(f"  corr={r3:+.4f}  p={p3:.4f}  n={len(panel_valid)}  -> {'PASS' if gate3_pass else 'FAIL'}")

    overall = gate1_pass and gate2_pass and gate3_pass
    print(f"\n{'='*90}\nOVERALL DISPOSITION: {'★ SUPPORTED ★' if overall else 'NOT SUPPORTED'}\n{'='*90}")

    # Combined return series (dev+validation), aligned to predicted direction,
    # matching this project's established H_CCCCCC-family logging convention.
    panel_all = pd.concat([panel_dev, panel_valid], ignore_index=True)
    aligned_all = (np.sign(panel_all["morning_move"]) * panel_all["last_hour_move"]).tolist()

    log_trial(
        hypothesis_id="H_JJJJJJ_late_session_trend_confirmation_mnq",
        description=(
            "Morning trend (09:30 open -> 14:00 close) predicts the LAST HOUR of the "
            "session's (15:00 -> close) own direction -- confirmation via late-session "
            "market-on-close/index-rebalancing flow (Kathy Lien corpus, inspiration only, "
            "RESEARCH_RULES.md 0.25), genuinely new construction. Predicted POSITIVE. "
            f"Gate1(dev)={'PASS' if gate1_pass else 'FAIL'} r={r1:+.4f} p={p1:.4f}; "
            f"Gate2(materiality)={'PASS' if gate2_pass else 'FAIL'} mean={mean2:+.4f}pt p={p2:.4f}; "
            f"Gate3(validation)={'PASS' if gate3_pass else 'FAIL'} r={r3:+.4f} p={p3:.4f}. "
            f"Overall: {'SUPPORTED' if overall else 'NOT SUPPORTED'}."
        ),
        parameters={
            "dev_start": str(DEV_START), "dev_end": str(DEV_END),
            "valid_start": str(VALID_START), "valid_end": str(VALID_END),
            "morning_checkpoint": "14:00", "last_hour_start": "15:00",
            "materiality_floor": MATERIALITY_FLOOR,
        },
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=len(panel_all),
        sharpe_ratio=None,
        return_series=aligned_all,
        return_series_horizon="last_hour_aligned",
    )
    print("\nLogged to reports/variant_budget_log.jsonl as H_JJJJJJ_late_session_trend_confirmation_mnq.")


if __name__ == "__main__":
    main()
