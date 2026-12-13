"""Phase 10 -- Hypothesis ZZZZZ (total early move, low-volume-conditioned,
the FINAL trial under the current MNQ variant budget): budget-free CPCV
path-stability check on the already-computed VALIDATION-block near-miss
(n=110, r=+0.0725, p=0.4515). NOT a new hypothesis test and NOT logged
against the (fully exhausted) MNQ variant budget -- reuses ZZZZZ's own
already-frozen construction exactly as specified, purely to check whether
its correctly-signed-but-non-significant validation result is a broadly
stable pattern within its own subsample or fragile/outlier-driven --
matching this project's own established convention (e.g.
phase10_hypothesis_xxx_cpcv.py, phase10_hypothesis_yyy_cpcv_robustness.py).
"""
from __future__ import annotations

import sys
from datetime import date, timedelta
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_zzzzz_total_early_move_low_volume_mnq import DEV_END, DEV_START, VALID_END, VALID_START, build_combined_panel

N_GROUPS = 5  # smaller than the usual 8 -- n=110 in the validation subset is itself already thin
ALPHA = 0.05


def main():
    print(f"Rebuilding ZZZZZ's own already-frozen dev-block panel to recover the frozen volume threshold "
          f"({DEV_START} -> {DEV_END})...")
    dev_merged = build_combined_panel(DEV_START, DEV_END, DEV_START - timedelta(days=10), DEV_END)
    frozen_threshold = float(dev_merged["volume_ratio"].median())
    print(f"  Frozen threshold: {frozen_threshold:.4f}")

    print(f"\nRebuilding ZZZZZ's own already-frozen VALIDATION-block panel ({VALID_START} -> {VALID_END})...")
    valid_merged = build_combined_panel(VALID_START, VALID_END, VALID_START - timedelta(days=40), VALID_END)
    valid_low = valid_merged[valid_merged["volume_ratio"] < frozen_threshold].sort_values("date").reset_index(drop=True)
    n = len(valid_low)
    print(f"n={n} (matches ZZZZZ's own already-reported validation-block low-volume subset count)")

    early = valid_low["total_early_move"].to_numpy()
    rest = valid_low["rest_move"].to_numpy()

    print("\n" + "=" * 78)
    print(f"CPCV PATH-STABILITY -- {N_GROUPS} chronological groups, C({N_GROUPS},2) combinatorial 2-group paths")
    print("=" * 78)
    group_ids = np.array_split(np.arange(n), N_GROUPS)
    results = []
    for test_groups in combinations(range(N_GROUPS), 2):
        idx = np.concatenate([group_ids[g] for g in test_groups])
        if len(idx) < 8:
            continue
        r, p = stats.pearsonr(early[idx], rest[idx])
        results.append({
            "test_groups": test_groups, "n": len(idx), "r": r, "p": p,
            "correctly_signed": r > 0,
            "significant_and_correct": (r > 0) and (p < ALPHA),
        })

    results_df = pd.DataFrame(results)
    print(f"  {len(results_df)} combinatorial paths (of C({N_GROUPS},2)={N_GROUPS*(N_GROUPS-1)//2} possible)")
    print(f"  Full-sample single estimate: r={stats.pearsonr(early, rest)[0]:+.4f}  "
          f"p={stats.pearsonr(early, rest)[1]:.4f}")
    print(f"  Mean of path r's: {results_df['r'].mean():+.4f}  (std: {results_df['r'].std():.4f})")
    print(f"  Min/Max path r: {results_df['r'].min():+.4f} / {results_df['r'].max():+.4f}")
    print(f"  Fraction of paths correctly signed (r>0): {results_df['correctly_signed'].mean():.1%}")
    print(f"  Fraction of paths BOTH significant AND correctly signed: "
          f"{results_df['significant_and_correct'].mean():.1%}")

    print("\n" + "=" * 78)
    print("Leave-one-month-out (a coarser, more interpretable cut given the small sample)")
    print("=" * 78)
    valid_low2 = valid_low.copy()
    valid_low2["month"] = pd.to_datetime(valid_low2["date"]).dt.to_period("M")
    months = sorted(valid_low2["month"].unique())
    print(f"  {len(months)} distinct calendar months present in the validation low-volume subset")
    for m in months:
        keep = valid_low2["month"] != m
        sub = valid_low2[keep]
        if len(sub) < 15:
            continue
        r, p = stats.pearsonr(sub["total_early_move"], sub["rest_move"])
        print(f"  excluding {m}: n={len(sub)}  r={r:+.4f}  p={p:.4f}")


if __name__ == "__main__":
    main()
