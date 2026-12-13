"""Phase 10 -- budget-free leave-one-calendar-month-out stability check on
the VALIDATION-block near-misses of Hypotheses UUUUU, XXXXX, and YYYYY --
completing, for all three of this session's remaining "correctly-signed-
but-underpowered" directional leads, the same diagnostic already run for
H_ZZZZZ (`phase10_hypothesis_zzzzz_cpcv_validation.py`). NOT a new
hypothesis test and NOT logged against the (fully exhausted) MNQ variant
budget -- reuses each hypothesis's own already-frozen construction
exactly as specified.
"""
from __future__ import annotations

import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.opening_volume_confirmed_direction_evidence_gathering import build_panel as build_uuuuu_panel
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_ttttt_rolling_baseline_joint_model import ROLLING_WINDOW, causal_rolling_ratio
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date
from scripts.streak_length_reversal_evidence_gathering import build_daily_moves, build_streak_panel
from scripts.total_early_move_continuation_evidence_gathering import (
    build_mnq_daily_panel,
    build_overnight_gaps,
    build_panel as build_yyyyy_panel,
)

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
STREAK_THRESHOLD = 3


def leave_one_month_out_corr(df: pd.DataFrame, x_col: str, y_col: str, date_col: str = "date"):
    df = df.copy()
    df["month"] = pd.to_datetime(df[date_col]).dt.to_period("M")
    months = sorted(df["month"].unique())
    results = []
    for m in months:
        sub = df[df["month"] != m]
        if len(sub) < 15:
            continue
        r, p = stats.pearsonr(sub[x_col], sub[y_col])
        results.append({"excluded_month": str(m), "n": len(sub), "r": r, "p": p})
    return pd.DataFrame(results)


def leave_one_month_out_mean(df: pd.DataFrame, val_col: str, date_col: str = "date"):
    df = df.copy()
    df["month"] = pd.to_datetime(df[date_col]).dt.to_period("M")
    months = sorted(df["month"].unique())
    results = []
    for m in months:
        sub = df[df["month"] != m]
        if len(sub) < 10:
            continue
        res = block_bootstrap_mean(sub[val_col].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        results.append({"excluded_month": str(m), "n": len(sub), "mean": res.point_estimate, "p": res.p_value})
    return pd.DataFrame(results)


def uuuuu_validation_subset():
    rth = build_rth_bars(DEV_START, VALID_END)
    panel = build_uuuuu_panel(rth)
    panel = panel.sort_values("date").reset_index(drop=True)
    panel["volume_ratio"] = causal_rolling_ratio(panel["opening_volume"], ROLLING_WINDOW)
    panel = panel.dropna(subset=["volume_ratio"]).reset_index(drop=True)
    panel["date_ts"] = pd.to_datetime(panel["date"])
    dev = panel[(panel["date_ts"] >= pd.Timestamp(DEV_START)) & (panel["date_ts"] <= pd.Timestamp(DEV_END))]
    valid = panel[(panel["date_ts"] >= pd.Timestamp(VALID_START)) & (panel["date_ts"] <= pd.Timestamp(VALID_END))]
    dev_median = dev["volume_ratio"].median()
    return valid[valid["volume_ratio"] < dev_median].copy()


def xxxxx_validation_subset():
    rth = build_rth_bars(VALID_START, VALID_END)
    daily = build_daily_moves(rth)
    panel = build_streak_panel(daily)
    return panel[panel["prior_streak_len"] >= STREAK_THRESHOLD].copy()


def yyyyy_validation_subset():
    rth = build_rth_bars(VALID_START, VALID_END)
    daily = build_mnq_daily_panel(rth)
    full_minute = load_continuous_front_month(start=VALID_START - timedelta(days=40), end=VALID_END)
    full_minute = build_corrected_trading_date(full_minute)
    gaps = build_overnight_gaps(full_minute, daily)
    return build_yyyyy_panel(daily, gaps)


def main():
    print(f"\n{'='*90}\nH_UUUUU -- validation-block low-volume subset, leave-one-month-out\n{'='*90}")
    uuuuu_valid = uuuuu_validation_subset()
    print(f"n = {len(uuuuu_valid)}")
    r_full, p_full = stats.pearsonr(uuuuu_valid["opening_move"], uuuuu_valid["rest_move"])
    print(f"Full subset: r={r_full:+.4f}  p={p_full:.4f}")
    lomo = leave_one_month_out_corr(uuuuu_valid, "opening_move", "rest_move")
    print(f"{len(lomo)} distinct months; positive in {int((lomo['r'] > 0).sum())}/{len(lomo)} leave-one-out cuts")
    print(f"  r range across cuts: [{lomo['r'].min():+.4f}, {lomo['r'].max():+.4f}]")

    print(f"\n{'='*90}\nH_XXXXX -- validation-block long-streak subset, leave-one-month-out\n{'='*90}")
    xxxxx_valid = xxxxx_validation_subset()
    print(f"n = {len(xxxxx_valid)}")
    full_res = block_bootstrap_mean(xxxxx_valid["aligned_move"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
    print(f"Full subset: mean={full_res.point_estimate:+.4f}pt  p={full_res.p_value:.4f}")
    lomo_x = leave_one_month_out_mean(xxxxx_valid, "aligned_move")
    print(f"{len(lomo_x)} distinct months; negative (correctly signed) in "
          f"{int((lomo_x['mean'] < 0).sum())}/{len(lomo_x)} leave-one-out cuts")
    if len(lomo_x) > 0:
        print(f"  mean range across cuts: [{lomo_x['mean'].min():+.4f}, {lomo_x['mean'].max():+.4f}]pt")

    print(f"\n{'='*90}\nH_YYYYY -- validation-block (full sample, no subsetting), leave-one-month-out\n{'='*90}")
    yyyyy_valid = yyyyy_validation_subset()
    print(f"n = {len(yyyyy_valid)}")
    r_full_y, p_full_y = stats.pearsonr(yyyyy_valid["total_early_move"], yyyyy_valid["rest_move"])
    print(f"Full subset: r={r_full_y:+.4f}  p={p_full_y:.4f}")
    lomo_y = leave_one_month_out_corr(yyyyy_valid, "total_early_move", "rest_move")
    print(f"{len(lomo_y)} distinct months; positive in {int((lomo_y['r'] > 0).sum())}/{len(lomo_y)} leave-one-out cuts")
    print(f"  r range across cuts: [{lomo_y['r'].min():+.4f}, {lomo_y['r'].max():+.4f}]")


if __name__ == "__main__":
    main()
