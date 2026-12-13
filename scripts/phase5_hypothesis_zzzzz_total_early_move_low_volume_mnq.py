"""Phase 5 -- Hypothesis ZZZZZ (FINAL trial under the current MNQ variant
budget): total early move (overnight gap + opening window), conditioned on
LOW relative opening-window volume. Implements EXACTLY the frozen
pre-registration in
`reports/PHASE5_HYPOTHESIS_ZZZZZ_PREREGISTRATION.md`. Nothing here may be
adjusted based on the validation-block result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.variant_budget import log_trial
from scripts.opening_volume_confirmed_direction_evidence_gathering import build_panel as build_volume_panel
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_ttttt_rolling_baseline_joint_model import ROLLING_WINDOW, causal_rolling_ratio
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date
from scripts.total_early_move_continuation_evidence_gathering import (
    _self_test,
    build_mnq_daily_panel,
    build_overnight_gaps,
    build_panel as build_early_move_panel,
)

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)


def build_combined_panel(rth_start: date, rth_end: date, load_start: date, load_end: date):
    rth = build_rth_bars(rth_start, rth_end)

    # Total early move (H_YYYYY's own construction, reused verbatim).
    daily = build_mnq_daily_panel(rth)
    full_minute = load_continuous_front_month(start=load_start, end=load_end)
    full_minute = build_corrected_trading_date(full_minute)
    gaps = build_overnight_gaps(full_minute, daily)
    early_move_panel = build_early_move_panel(daily, gaps)

    # Relative opening-window volume (H_UUUUU's own construction, reused verbatim).
    volume_panel = build_volume_panel(rth)
    volume_panel["volume_ratio"] = causal_rolling_ratio(volume_panel["opening_volume"], ROLLING_WINDOW)
    volume_panel = volume_panel.dropna(subset=["volume_ratio"])

    merged = early_move_panel.merge(volume_panel[["date", "volume_ratio"]], on="date", how="inner")
    return merged


def run_gate(rth_start: date, rth_end: date, load_start: date, load_end: date, frozen_threshold, label: str):
    merged = build_combined_panel(rth_start, rth_end, load_start, load_end)

    if frozen_threshold is None:
        frozen_threshold = float(merged["volume_ratio"].median())
        print(f"  Frozen (dev-derived) volume_ratio median threshold: {frozen_threshold:.4f}")

    low_vol = merged[merged["volume_ratio"] < frozen_threshold]
    print(f"  n = {len(low_vol)} (low-volume subset, out of {len(merged)} total)")
    if len(low_vol) < 10:
        print("  Too few qualifying days for a meaningful test.")
        return low_vol, frozen_threshold, float("nan"), float("nan"), False

    r, p = stats.pearsonr(low_vol["total_early_move"], low_vol["rest_move"])
    passed = (r > 0) and (p < 0.05)
    print(f"  r={r:+.4f}  p={p:.4f}")
    print(f"  {label} (r>0 AND p<0.05): {'PASS' if passed else 'FAIL'}")
    return low_vol, frozen_threshold, r, p, passed


def main():
    _self_test()

    print(f"\n{'='*90}\nGATE 1 -- DEV BLOCK (already examined during Discovery)\n{'='*90}")
    dev_low, frozen_threshold, r_dev, p_dev, gate1_pass = run_gate(
        DEV_START, DEV_END, DEV_START - timedelta(days=10), DEV_END, None, "Gate 1"
    )

    print(f"\n{'='*90}\nGATE 2 -- VALIDATION BLOCK (2024, genuinely blind, frozen dev threshold applied unchanged)\n{'='*90}")
    valid_low, _, r_valid, p_valid, gate2_pass = run_gate(
        VALID_START, VALID_END, VALID_START - timedelta(days=40), VALID_END, frozen_threshold, "Gate 2"
    )

    print(f"\n{'='*90}\nDECISION: {'SUPPORTED' if (gate1_pass and gate2_pass) else 'NOT SUPPORTED'}\n{'='*90}")

    log_trial(
        hypothesis_id="H_ZZZZZ_total_early_move_low_volume_mnq",
        description=(
            "FINAL trial under the current MNQ variant budget. Total early move (overnight gap + opening "
            "window, H_YYYYY's own construction) conditioned on LOW relative opening-window volume (H_UUUUU's "
            "own construction) -- a genuine synthesis of this session's two strongest prior directional leads, "
            "neither of which tested this specific joint construction. Discovery-phase dev result was the "
            "strongest and most decisive found this entire session (r=+0.1821, p=0.0000, n=505), with a "
            "clean year-robustness profile (3 of 4 years correctly signed, 2022 the strongest not 2020, no "
            "year significantly opposing) explicitly checked before spending this final trial. "
            f"Gate1(dev,n={len(dev_low)}): r={r_dev:+.4f} p={p_dev:.4f} (frozen threshold={frozen_threshold:.4f}). "
            f"Gate2(validation,n={len(valid_low)}): r={r_valid:+.4f} p={p_valid:.4f}. "
            f"Decision: {'SUPPORTED' if (gate1_pass and gate2_pass) else 'NOT SUPPORTED'}."
        ),
        phase="phase5",
        fold_or_split="dev_2020_2023_then_validation_2024",
        return_series=list(dev_low["rest_move"]) + list(valid_low["rest_move"]),
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
