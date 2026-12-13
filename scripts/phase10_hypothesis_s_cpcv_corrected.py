"""Phase 10 -- re-run of the CPCV variance-reduction check
(`phase10_hypothesis_s_cpcv.py`) under the FULLY CORRECTED trading-day
construction (`phase8_hypothesis_s_full_correction_retest.py`), now that
the Sunday/holiday session-boundary bug fix is complete and verified
(`reports/PHASE8_HYPOTHESIS_S_SUNDAY_CONTAMINATION_CRITICAL_FINDING.md`).

Same method as the original: partition the corrected n=141 effective bets
into N=8 contiguous chronological groups, generate all C(8,2)=28
combinatorial 2-group test paths, purge any bet whose 5-trading-day label
window crosses from an included group into an excluded adjacent one, and
report the resulting distribution of point estimates -- not a single
number, the distribution itself is the result. Purpose unchanged: does
the corrected pooled estimate (+65.81 pts, p=0.0560) hold up as a STABLE
distribution across combinatorial partitions, or swing wildly depending
on which sub-periods are included.

Diagnostic bug-correction re-run of an already-run validation-rigor
exercise, not a new hypothesis test. Not logged against the variant
budget, same convention as every other Phase 8/10 correction this
session.
"""
from __future__ import annotations

from datetime import date
from itertools import combinations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.phase8_hypothesis_s_full_correction_retest import build_fully_corrected_profile
from scripts.phase8_hypothesis_s_intraday_characterization import build_signal_events

N_GROUPS = 8
ALPHA = 0.05
MATERIALITY_FLOOR = 2.0


def build_effective_bets() -> pd.DataFrame:
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    profile = build_fully_corrected_profile(minute)
    eff = build_signal_events(profile)

    closes = profile["close"].to_numpy()
    n = len(closes)
    profile["fwd_ret_5d"] = np.r_[closes[5:] - closes[:-5], [np.nan] * 5]
    profile["exit_row_idx"] = np.r_[np.arange(5, n), [np.nan] * 5]

    idx = eff["signal_row_idx"].to_numpy()
    eff["fwd_ret_5d"] = [profile["fwd_ret_5d"].iloc[i] for i in idx]
    eff["exit_row_idx"] = [profile["exit_row_idx"].iloc[i] for i in idx]
    eff = eff.dropna(subset=["fwd_ret_5d", "exit_row_idx"]).reset_index(drop=True)
    eff["exit_row_idx"] = eff["exit_row_idx"].astype(int)
    return eff


def main():
    eff = build_effective_bets()
    print(f"Effective bets (FULLY CORRECTED construction): {len(eff)}\n")

    min_idx, max_idx = eff["row_idx"].min(), eff["row_idx"].max()
    group_edges = np.linspace(min_idx, max_idx + 1, N_GROUPS + 1)
    eff["group"] = pd.cut(eff["row_idx"], bins=group_edges, labels=False, include_lowest=True)

    print("Bets per chronological group:")
    print(eff["group"].value_counts().sort_index().to_string())
    print()

    group_boundaries = {g: (group_edges[g], group_edges[g + 1]) for g in range(N_GROUPS)}

    results = []
    for test_groups in combinations(range(N_GROUPS), 2):
        included_groups = set(test_groups)
        excluded_groups = set(range(N_GROUPS)) - included_groups

        path_bets = eff[eff["group"].isin(included_groups)].copy()
        keep_mask = []
        for _, row in path_bets.iterrows():
            g = int(row["group"])
            exit_idx = row["exit_row_idx"]
            _, group_hi = group_boundaries[g]
            crosses_into_excluded = exit_idx >= group_hi and (g + 1) in excluded_groups
            keep_mask.append(not crosses_into_excluded)
        path_bets = path_bets[keep_mask]

        if len(path_bets) < 10:
            continue

        res = block_bootstrap_mean(path_bets["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        significant = res.p_value < ALPHA and res.point_estimate > 0
        material = res.point_estimate > MATERIALITY_FLOOR
        results.append({
            "test_groups": test_groups, "n": len(path_bets),
            "mean": res.point_estimate, "p": res.p_value,
            "significant": significant, "material": material,
        })

    results_df = pd.DataFrame(results)
    print(f"=== CPCV: {len(results_df)} combinatorial test paths (C({N_GROUPS},2)={N_GROUPS*(N_GROUPS-1)//2} "
          "possible, some dropped for too few bets after purging) ===\n")
    print(results_df[["test_groups", "n", "mean", "p", "significant", "material"]].to_string(index=False))

    print(f"\n=== Distribution summary across all {len(results_df)} paths ===")
    print(f"Mean of path means: {results_df['mean'].mean():+.2f} pts (corrected pooled single-estimate was +65.81 pts)")
    print(f"Std of path means: {results_df['mean'].std():.2f} pts")
    print(f"Min/Max path mean: {results_df['mean'].min():+.2f} / {results_df['mean'].max():+.2f} pts")
    print(f"Fraction of paths with mean > 0: {(results_df['mean'] > 0).mean():.1%}")
    print(f"Fraction of paths individually significant (p<{ALPHA}): {results_df['significant'].mean():.1%}")
    print(f"Fraction of paths meeting BOTH significant+material: "
          f"{(results_df['significant'] & results_df['material']).mean():.1%}")

    print("\nDiagnostic bug-correction re-run (Phase 10, CPCV). Not logged against the variant budget.")


if __name__ == "__main__":
    main()
