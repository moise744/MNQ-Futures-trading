"""Phase 10 -- Combinatorial Purged Cross-Validation (CPCV) on Hypothesis S.

Per RESEARCH_RULES.md 0.5/0.8: CPCV is a SUPPLEMENTARY validation upgrade to the
project's core chronological walk-forward split -- its stated purpose here
is to REDUCE ESTIMATE VARIANCE for a single already-frozen strategy across
a distribution of purged paths, not to search over variants (H_S has no
tunable parameters left to search; its construction was frozen at
pre-registration). This is therefore NOT the classic AFML "PBO" use case
(ranking many competing variants by in-sample performance to see if the
best one holds out-of-sample) -- there is only one frozen rule here. What
IS directly applicable and useful: does H_S's point estimate (+84.96 pts,
p=0.0044 on the single pooled 2020-2023 estimate) hold up as a STABLE
distribution across many different combinatorial partitions of the same
underlying data, or does it swing wildly depending on which specific
sub-periods happen to be included -- exactly the kind of estimation-
variance question CPCV is designed to answer.

Method: partition the 171 effective (already non-overlapping) H_S bets into
N=8 contiguous chronological groups spanning the 2020-2023 development
block. Generate all C(8,2)=28 combinatorial "2-group test paths". For each
path, purge any bet whose 5-trading-day label window would cross from an
INCLUDED group into an adjacent EXCLUDED group (the same overlap-leakage
principle `engine/features/purged_cv.py` already applies at annual
boundaries, applied here at each of the 8 group boundaries). Report the
resulting distribution of point estimates and significance across all 28
paths -- not a single number, the distribution itself is the result.

Not a new hypothesis test, not logged against the variant budget (already
at its 45-trial ceiling) -- a diagnostic/validation-rigor exercise on an
already-tested hypothesis, per RESEARCH_RULES.md 0.20.
"""
from __future__ import annotations

from datetime import date, timedelta
from itertools import combinations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MIN_GAP = 5
N_GROUPS = 8
ALPHA = 0.05
MATERIALITY_FLOOR = 2.0


def build_effective_bets() -> pd.DataFrame:
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()
    minute["date_only"] = minute.index.date

    records = []
    for day, g in minute.groupby("date_only"):
        if len(g) < 30:
            continue
        poc, vah, val = compute_value_area(g["close"].to_numpy(), g["volume"].to_numpy(), BUCKET_SIZE, VALUE_AREA_PCT)
        if poc is None:
            continue
        records.append({"date_only": day, "val": val, "close": g["close"].iloc[-1]})
    profile = pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)
    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]

    closes = profile["close"].to_numpy()
    profile["fwd_ret_5d"] = np.r_[closes[5:] - closes[:-5], [np.nan] * 5]
    profile["exit_row_idx"] = np.r_[np.arange(5, len(profile)), [np.nan] * 5]

    raw_sample = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    profile_idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw_sample["row_idx"] = raw_sample["date_only"].map(profile_idx_by_date)

    selected_rows = []
    last_taken_idx = -np.inf
    for _, row in raw_sample.iterrows():
        if row["row_idx"] - last_taken_idx >= MIN_GAP:
            selected_rows.append(row)
            last_taken_idx = row["row_idx"]
    eff = pd.DataFrame(selected_rows).reset_index(drop=True).dropna(subset=["fwd_ret_5d", "exit_row_idx"])
    eff["exit_row_idx"] = eff["exit_row_idx"].astype(int)
    return eff


def main():
    eff = build_effective_bets()
    print(f"Effective bets: {len(eff)}\n")

    # Chronological grouping into N_GROUPS equal-sized (by ROW INDEX span, i.e. by trading days, not
    # by bet count) contiguous groups.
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

        # Purge: drop any bet in an included group whose exit_row_idx crosses into an EXCLUDED
        # adjacent group's range (label-window overlap leakage, AFML Ch.7 principle).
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
    print(f"Mean of path means: {results_df['mean'].mean():+.2f} pts (pooled single-estimate was +84.96 pts)")
    print(f"Std of path means: {results_df['mean'].std():.2f} pts")
    print(f"Min/Max path mean: {results_df['mean'].min():+.2f} / {results_df['mean'].max():+.2f} pts")
    print(f"Fraction of paths with mean > 0: {(results_df['mean'] > 0).mean():.1%}")
    print(f"Fraction of paths individually significant (p<{ALPHA}): {results_df['significant'].mean():.1%}")
    print(f"Fraction of paths meeting BOTH significant+material: "
          f"{(results_df['significant'] & results_df['material']).mean():.1%}")

    print("\nDiagnostic (Phase 10, CPCV variance-reduction check per RESEARCH_RULES.md 0.5/0.8). "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
