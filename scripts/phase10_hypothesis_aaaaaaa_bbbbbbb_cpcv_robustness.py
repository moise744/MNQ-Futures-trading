"""Phase 10 -- Hypotheses AAAAAAA (VXN -> next day's opening 30-min range)
and BBBBBBB (VXN -> next day's closing 30-min range): budget-free CPCV
path-stability check on each already-computed pooled dev+validation
panel. NOT a new hypothesis test, NOT logged against the MNQ variant
budget -- reuses each hypothesis's own already-frozen construction
exactly as specified, matching this project's own established convention
(phase10_hypothesis_zzzzzz_cpcv_robustness.py and similar).
"""
from __future__ import annotations

import sys
from datetime import date
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_aaaaaaa_vxn_opening_range_mnq import load_vxn, build_panel as build_aaaaaaa_panel
from scripts.phase5_hypothesis_bbbbbbb_vxn_closing_range_mnq import build_panel as build_bbbbbbb_panel

DEV_START, DEV_END = date(2020, 1, 1), date(2023, 12, 31)
VALID_START, VALID_END = date(2024, 1, 1), date(2024, 12, 31)
N_GROUPS = 8
ALPHA = 0.05


def rebuild_panel(build_fn, target_col: str) -> pd.DataFrame:
    vxn = load_vxn()
    rth_dev = build_rth_bars(DEV_START, DEV_END)
    rth_dev["trading_date"] = pd.to_datetime(rth_dev["trading_date"])
    panel_dev = build_fn(rth_dev, vxn, DEV_START, DEV_END)
    rth_valid = build_rth_bars(VALID_START, VALID_END)
    rth_valid["trading_date"] = pd.to_datetime(rth_valid["trading_date"])
    panel_valid = build_fn(rth_valid, vxn, VALID_START, VALID_END)
    print(f"  dev n={len(panel_dev)}, validation n={len(panel_valid)}")
    return pd.concat([panel_dev, panel_valid], ignore_index=True).sort_values("date").reset_index(drop=True)


def cpcv_check(xs: np.ndarray, ys: np.ndarray, n_groups: int, label: str):
    n = len(xs)
    print(f"\n{'='*80}\n{label} -- {n_groups} chronological groups, "
          f"C({n_groups},2) combinatorial 2-group paths\n{'='*80}")
    group_ids = np.array_split(np.arange(n), n_groups)
    full = block_bootstrap_correlation(xs.tolist(), ys.tolist(), block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Full-sample estimate: r={full.point_estimate:+.4f}  p={full.p_value:.4f}")
    results = []
    for test_groups in combinations(range(n_groups), 2):
        idx = np.concatenate([group_ids[g] for g in test_groups])
        if len(idx) < 8:
            continue
        gate = block_bootstrap_correlation(xs[idx].tolist(), ys[idx].tolist(), block_size=1, n_bootstrap=1000, seed=0)
        results.append({"r": gate.point_estimate, "p": gate.p_value,
                         "correctly_signed": gate.point_estimate > 0,
                         "significant_and_correct": (gate.point_estimate > 0) and (gate.p_value < ALPHA)})
    results_df = pd.DataFrame(results)
    n_paths = len(results_df)
    n_correct = results_df["correctly_signed"].sum()
    n_sig_correct = results_df["significant_and_correct"].sum()
    print(f"  {n_paths} combinatorial paths (of C({n_groups},2)={n_groups*(n_groups-1)//2} possible)")
    print(f"  Mean of path r's: {results_df['r'].mean():+.4f}  (std: {results_df['r'].std():.4f})")
    print(f"  Correctly signed: {n_correct}/{n_paths} ({100*n_correct/n_paths:.1f}%)")
    print(f"  Both correctly signed AND independently significant: {n_sig_correct}/{n_paths} "
          f"({100*n_sig_correct/n_paths:.1f}%)")


def leave_one_month_out(panel: pd.DataFrame, x_col: str, y_col: str):
    panel = panel.copy()
    panel["month"] = pd.to_datetime(panel["date"]).dt.to_period("M")
    months = sorted(panel["month"].unique())
    print(f"\n{'='*80}\nLeave-one-calendar-month-out ({len(months)} distinct months)\n{'='*80}")
    n_correct, n_sig_correct = 0, 0
    r_values = []
    for m in months:
        subset = panel[panel["month"] != m]
        gate = block_bootstrap_correlation(subset[x_col].tolist(), subset[y_col].tolist(),
                                            block_size=1, n_bootstrap=500, seed=0)
        r_values.append(gate.point_estimate)
        if gate.point_estimate > 0:
            n_correct += 1
            if gate.p_value < ALPHA:
                n_sig_correct += 1
    print(f"  Correctly signed on exclusion: {n_correct}/{len(months)} ({100*n_correct/len(months):.1f}%)")
    print(f"  Both correctly signed AND significant on exclusion: {n_sig_correct}/{len(months)} "
          f"({100*n_sig_correct/len(months):.1f}%)")
    print(f"  r range across exclusions: [{min(r_values):+.4f}, {max(r_values):+.4f}]")


def main():
    print("=" * 90)
    print("HYPOTHESIS AAAAAAA (VXN -> opening 30-min range)")
    print("=" * 90)
    panel_a = rebuild_panel(build_aaaaaaa_panel, "next_opening_range")
    cpcv_check(panel_a["VXNCLS"].to_numpy(), panel_a["next_opening_range"].to_numpy(), N_GROUPS,
               "Pooled dev+validation (n=%d)" % len(panel_a))
    leave_one_month_out(panel_a, "VXNCLS", "next_opening_range")

    print("\n\n" + "=" * 90)
    print("HYPOTHESIS BBBBBBB (VXN -> closing 30-min range)")
    print("=" * 90)
    panel_b = rebuild_panel(build_bbbbbbb_panel, "next_closing_range")
    cpcv_check(panel_b["VXNCLS"].to_numpy(), panel_b["next_closing_range"].to_numpy(), N_GROUPS,
               "Pooled dev+validation (n=%d)" % len(panel_b))
    leave_one_month_out(panel_b, "VXNCLS", "next_closing_range")


if __name__ == "__main__":
    main()
