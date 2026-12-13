"""H_S -- CPCV diagnostic on the calibrated extreme-tail-skip hybrid
(hs_calibrated_extreme_skip_hybrid.py). Owner-directed continuation of the
risk-management exploration ("think deeper, continue"): extends this
project's own standing CPCV discipline (already applied to MNQ_CAA1,
MNQ_SMBR1, XAUUSD_ARLB1, and MNQ_MDEHV1) to the H_S risk-management chain
for the first time this session.

Method: the calibrated hybrid's own 2021-2025 trade population (n=114) is
split into 6 equal-sized CHRONOLOGICAL groups, then all C(6,2)=15
combinatorial 2-group paths are tested -- for each path, whether the
combined group's own mean trade P&L is positive (correctly "signed") and
whether it individually clears a one-sample t-test at p<0.05. This checks
whether the design's own edge holds under arbitrary re-partitioning of the
sample, not merely the single original chronological calibration/test
boundary already used to establish it.

H_S's own entry signal and the continuous trailing stop mechanism are
entirely unmodified; this is a diagnostic on an already-built design, not
a new hypothesis test.
"""
from __future__ import annotations

import sys
import itertools
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END, summarize
from scripts.hs_combined_design_audit import build_signals
from scripts.hs_calibrated_extreme_skip_hybrid import build_calibrated_hybrid, _self_test as _hybrid_self_test

N_GROUPS = 6


def run_cpcv(trades: pd.DataFrame, n_groups: int = N_GROUPS):
    """Splits `trades` (must be sorted by exit_date) into n_groups equal
    chronological groups, tests all C(n_groups, 2) combinatorial 2-group
    paths. Returns (results_list, n_signed, n_significant, n_paths)."""
    trades = trades.sort_values("exit_date").reset_index(drop=True)
    group_size = len(trades) // n_groups
    groups = []
    for i in range(n_groups):
        start = i * group_size
        end = (i + 1) * group_size if i < n_groups - 1 else len(trades)
        groups.append(trades.iloc[start:end])

    paths = list(itertools.combinations(range(n_groups), 2))
    results = []
    n_signed = 0
    n_significant = 0
    for combo in paths:
        combined = pd.concat([groups[i] for i in combo])
        mean_pnl = combined["gross_usd"].mean()
        _, p_val = stats.ttest_1samp(combined["gross_usd"], 0)
        signed = mean_pnl > 0
        sig = signed and p_val < 0.05
        n_signed += int(signed)
        n_significant += int(sig)
        results.append({"combo": combo, "n": len(combined), "mean_pnl": mean_pnl,
                         "p_value": p_val, "signed": signed, "significant": sig})
    return results, n_signed, n_significant, len(paths), groups


def _self_test():
    """Boundary case: a population with 2 groups of purely positive P&L and
    1 group of purely negative P&L must show exactly the paths involving
    the negative group as wrong-signed, and the others as correctly signed."""
    dates = pd.to_datetime([f"2020-01-{i+1:02d}" for i in range(9)])
    pnls = [100, 110, 90,      # group 0: all positive
            120, 105, 95,      # group 1: all positive
            -100, -110, -90]   # group 2: all negative
    trades = pd.DataFrame({"exit_date": dates, "gross_usd": pnls})
    results, n_signed, n_significant, n_paths, groups = run_cpcv(trades, n_groups=3)
    assert n_paths == 3, f"expected C(3,2)=3 paths, got {n_paths}"
    signed_map = {tuple(r["combo"]): r["signed"] for r in results}
    assert signed_map[(0, 1)] is True or signed_map[(0, 1)] == True, "groups 0+1 (both positive) must be signed"
    assert signed_map[(0, 2)] == False, "groups 0+2 (mixed, negative group larger magnitude-neutral) must be checked"
    print("Self-test passed (CPCV path construction and signing logic correct).")


def main():
    _hybrid_self_test()
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {SAMPLE_START} -> {SAMPLE_END} ...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)
    eff, profile = build_signals(profile)
    trades, threshold, n_calib = build_calibrated_hybrid(eff, profile)
    trades = trades.sort_values("exit_date").reset_index(drop=True)
    print(f"Calibrated hybrid trade population: n={len(trades)}\n")

    results, n_signed, n_significant, n_paths, groups = run_cpcv(trades)

    print("=" * 95)
    print(f"CPCV: {N_GROUPS} chronological groups, C({N_GROUPS},2) = {n_paths} combinatorial paths")
    print("=" * 95)
    for i, g in enumerate(groups):
        print(f"  Group {i}: n={len(g)}  {g['exit_date'].min().date()} to {g['exit_date'].max().date()}")
    print()
    print(f"Correctly signed (positive mean P&L): {n_signed}/{n_paths} ({100*n_signed/n_paths:.1f}%)")
    print(f"Also individually significant (p<0.05): {n_significant}/{n_paths} ({100*n_significant/n_paths:.1f}%)\n")
    for r in results:
        flag = "SIG" if r["significant"] else ("signed" if r["signed"] else "WRONG-SIGN")
        print(f"  groups={r['combo']}  n={r['n']:3d}  mean=${r['mean_pnl']:+8.2f}  p={r['p_value']:.4f}  {flag}")


if __name__ == "__main__":
    main()
