"""Phase 5 -- Hypothesis VVVVV: overnight compression conditions whether the
opening-window move predicts rest-of-day direction. Implements EXACTLY the
frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_VVVVV_PREREGISTRATION.md`. Nothing here may be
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
from scripts.overnight_compression_opening_direction_evidence_gathering import (
    _self_test,
    build_mnq_daily_panel,
    build_overnight_ranges,
)
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_ttttt_rolling_baseline_joint_model import ROLLING_WINDOW, causal_rolling_ratio
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)


def build_panel(rth_start: date, rth_end: date, load_start: date, load_end: date):
    rth = build_rth_bars(rth_start, rth_end)
    daily = build_mnq_daily_panel(rth)

    full_minute = load_continuous_front_month(start=load_start, end=load_end)
    full_minute = build_corrected_trading_date(full_minute)

    trading_dates = daily["date"].tolist()
    overnight = build_overnight_ranges(full_minute, trading_dates)

    panel = daily.merge(overnight, on="date", how="inner")
    return panel


def main():
    _self_test()

    print(f"\n{'='*90}\nGATE 1 -- DEV BLOCK (already examined during Discovery)\n{'='*90}")
    dev_panel = build_panel(DEV_START, DEV_END, DEV_START - timedelta(days=10), DEV_END)
    dev_panel = dev_panel.copy()
    dev_panel["overnight_range_ratio"] = causal_rolling_ratio(dev_panel["overnight_range"], ROLLING_WINDOW)
    dev_panel = dev_panel.dropna(subset=["overnight_range_ratio"]).reset_index(drop=True)

    frozen_threshold = float(dev_panel["overnight_range_ratio"].median())
    print(f"Frozen (dev-derived) overnight_range_ratio median threshold: {frozen_threshold:.4f}")

    dev_compressed = dev_panel[dev_panel["overnight_range_ratio"] < frozen_threshold]
    r_dev, p_dev = stats.pearsonr(dev_compressed["opening_move"], dev_compressed["rest_move"])
    print(f"  n = {len(dev_compressed)}")
    print(f"  r={r_dev:+.4f}  p={p_dev:.4f}")
    gate1_pass = (r_dev > 0) and (p_dev < 0.05)
    print(f"  Gate 1 (r>0 AND p<0.05): {'PASS' if gate1_pass else 'FAIL'}")

    print(f"\n{'='*90}\nGATE 2 -- VALIDATION BLOCK (2024, genuinely blind, frozen dev threshold applied unchanged)\n{'='*90}")
    valid_panel = build_panel(VALID_START, VALID_END, VALID_START - timedelta(days=40), VALID_END)
    valid_panel = valid_panel.copy()

    # Frozen-threshold classification requires the SAME rolling-baseline construction, computed on the
    # validation block's own overnight_range series (a rolling window is inherently block-local -- there is no
    # dev-block overnight_range history available to extend into 2024 without crossing the block boundary --
    # but the CLASSIFICATION THRESHOLD ITSELF (the numeric ratio cutoff) is the frozen, dev-derived value,
    # never re-derived from validation's own median, exactly as pre-registered.
    valid_panel["overnight_range_ratio"] = causal_rolling_ratio(valid_panel["overnight_range"], ROLLING_WINDOW)
    valid_panel = valid_panel.dropna(subset=["overnight_range_ratio"]).reset_index(drop=True)

    valid_compressed = valid_panel[valid_panel["overnight_range_ratio"] < frozen_threshold]
    print(f"  n = {len(valid_compressed)}")
    if len(valid_compressed) < 10:
        print("  Too few qualifying validation-block days for a meaningful test.")
        gate2_pass = False
        r_valid, p_valid = float("nan"), float("nan")
    else:
        r_valid, p_valid = stats.pearsonr(valid_compressed["opening_move"], valid_compressed["rest_move"])
        print(f"  r={r_valid:+.4f}  p={p_valid:.4f}")
        gate2_pass = (r_valid > 0) and (p_valid < 0.05)
    print(f"  Gate 2 (r>0 AND p<0.05): {'PASS' if gate2_pass else 'FAIL'}")

    print(f"\n{'='*90}\nDECISION: {'SUPPORTED' if (gate1_pass and gate2_pass) else 'NOT SUPPORTED'}\n{'='*90}")

    log_trial(
        hypothesis_id="H_VVVVV_overnight_compression_opening_direction_mnq",
        description=(
            "Overnight compression (MNQ's own overnight range vs. its own 20-day rolling baseline) "
            "conditioning opening_move->rest_move continuation on MNQ. Genuinely new: conditions on the "
            "overnight REGIME that preceded the opening window, distinct from H_UUUUU's opening-window-volume "
            "conditioning and every other opening-window predictor tested this session. "
            f"Gate1(dev,n={len(dev_compressed)}): r={r_dev:+.4f} p={p_dev:.4f} (frozen threshold="
            f"{frozen_threshold:.4f}). Gate2(validation,n={len(valid_compressed)}): r={r_valid:+.4f} "
            f"p={p_valid:.4f}. Decision: {'SUPPORTED' if (gate1_pass and gate2_pass) else 'NOT SUPPORTED'}."
        ),
        phase="phase5",
        fold_or_split="dev_2020_2023_then_validation_2024",
        return_series=list(dev_compressed["rest_move"]) + list(valid_compressed["rest_move"]),
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
