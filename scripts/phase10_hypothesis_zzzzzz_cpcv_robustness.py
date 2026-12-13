"""Phase 10 -- Hypothesis ZZZZZZ (CBOE SKEW change -> first 30 minutes of
the NEXT RTH session): budget-free CPCV path-stability check on the
already-computed pooled dev+validation panel. NOT a new hypothesis test,
NOT logged against the MNQ variant budget -- reuses ZZZZZZ's own
already-frozen construction exactly as specified, purely to characterize
whether its dev-significant/validation-underpowered result (Gate 3:
n=240, r=+0.0820, p=0.2054) reflects a broadly stable relationship within
its own combined sample or a fragile, outlier-driven one, matching this
project's own established convention (phase10_hypothesis_llllll_cpcv_
robustness.py and similar).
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
from scripts.skew_index_mnq_directional_evidence_gathering import load_daily_skew
from scripts.phase5_hypothesis_zzzzzz_skew_change_first30min_mnq import build_windowed_panel, SPLIT_TIME

DEV_START, DEV_END = date(2020, 1, 1), date(2023, 12, 31)
VALID_START, VALID_END = date(2024, 1, 1), date(2024, 12, 31)
N_GROUPS = 8
ALPHA = 0.05


def rebuild_panel() -> pd.DataFrame:
    skew = load_daily_skew()
    rth_dev = build_rth_bars(DEV_START, DEV_END)
    rth_dev["trading_date"] = pd.to_datetime(rth_dev["trading_date"])
    panel_dev = build_windowed_panel(rth_dev, skew, SPLIT_TIME)
    rth_valid = build_rth_bars(VALID_START, VALID_END)
    rth_valid["trading_date"] = pd.to_datetime(rth_valid["trading_date"])
    panel_valid = build_windowed_panel(rth_valid, skew, SPLIT_TIME)
    print(f"dev n={len(panel_dev)} (matches ZZZZZZ's own already-reported dev-block count)")
    print(f"validation n={len(panel_valid)} (matches ZZZZZZ's own already-reported validation-block count)")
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
        results.append({"test_groups": test_groups, "n": len(idx), "r": gate.point_estimate,
                         "p": gate.p_value, "correctly_signed": gate.point_estimate > 0,
                         "significant_and_correct": (gate.point_estimate > 0) and (gate.p_value < ALPHA)})
    results_df = pd.DataFrame(results)
    n_paths = len(results_df)
    n_correct = results_df["correctly_signed"].sum()
    n_sig_correct = results_df["significant_and_correct"].sum()
    print(f"  {n_paths} combinatorial paths (of C({n_groups},2)={n_groups*(n_groups-1)//2} possible)")
    print(f"  Mean of path r's: {results_df['r'].mean():+.4f}  (std: {results_df['r'].std():.4f})")
    print(f"  Correctly signed: {n_correct}/{n_paths} ({100*n_correct/n_paths:.1f}%)")
    print(f"  Both correctly signed AND independently significant: {n_sig_correct}/{n_paths} ({100*n_sig_correct/n_paths:.1f}%)")
    return results_df


def leave_one_month_out(panel: pd.DataFrame):
    panel = panel.copy()
    panel["month"] = pd.to_datetime(panel["date"]).dt.to_period("M")
    months = sorted(panel["month"].unique())
    print(f"\n{'='*80}\nLeave-one-calendar-month-out ({len(months)} distinct months)\n{'='*80}")
    n_correct, n_sig_correct = 0, 0
    r_values = []
    for m in months:
        subset = panel[panel["month"] != m]
        gate = block_bootstrap_correlation(subset["skew_change"].tolist(), subset["next_first_window_move"].tolist(),
                                            block_size=1, n_bootstrap=500, seed=0)
        r_values.append(gate.point_estimate)
        if gate.point_estimate > 0:
            n_correct += 1
            if gate.p_value < ALPHA:
                n_sig_correct += 1
    print(f"  Correctly signed on exclusion: {n_correct}/{len(months)} ({100*n_correct/len(months):.1f}%)")
    print(f"  Both correctly signed AND significant on exclusion: {n_sig_correct}/{len(months)} ({100*n_sig_correct/len(months):.1f}%)")
    print(f"  r range across exclusions: [{min(r_values):+.4f}, {max(r_values):+.4f}]")


def main():
    panel = rebuild_panel()
    xs = panel["skew_change"].to_numpy()
    ys = panel["next_first_window_move"].to_numpy()

    cpcv_check(xs, ys, N_GROUPS, "Pooled dev+validation (n=%d)" % len(panel))
    leave_one_month_out(panel)


if __name__ == "__main__":
    main()
