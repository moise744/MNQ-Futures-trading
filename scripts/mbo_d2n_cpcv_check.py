"""D2N -- CPCV (Combinatorially Purged Cross-Validation) diagnostic, the
same standard check this project already ran for `MNQ_CAA1` (v22.12),
`XAUUSD_ARLB1` (v22.101), and `MNQ_SMBR1` before/around formal
registration -- D2N has not had this yet. Tests whether the edge holds
under arbitrary re-partitioning of the full 36-trade sample, independent
of the specific chronological dev/validation boundary already used
(`reports/MBO_D2N_2026_OOS_TEST.md`).

D2N's own entry/exit rule is entirely unmodified -- this is a diagnostic
on an already-frozen, unregistered candidate.
"""
from __future__ import annotations

import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean

N_GROUPS = 6   # ~6 trades/group for n=36, same "adapt group count to sample size" precedent
               # already used for the multi-day-extreme-HIGH-volume candidate (N_GROUPS=5, n~100)


def main():
    d2n = pd.read_csv("reports/_mbo_cache/d2n_2020_2026_oos_test.csv", parse_dates=["breakdown_date", "entry_date"])
    d2n = d2n.sort_values("entry_date").reset_index(drop=True)
    n = len(d2n)
    print(f"D2N pooled sample: n={n}, sorted chronologically 2020-2026", flush=True)

    groups = np.array_split(d2n.index.to_numpy(), N_GROUPS)
    print(f"Split into {N_GROUPS} chronological groups, sizes: {[len(g) for g in groups]}", flush=True)

    paths = list(combinations(range(N_GROUPS), 2))
    print(f"Testing all C({N_GROUPS},2) = {len(paths)} combinatorial 2-group paths...\n", flush=True)

    n_signed = 0
    n_significant = 0
    results = []
    for a, b in paths:
        idx = np.concatenate([groups[a], groups[b]])
        pts = d2n.loc[idx, "gross_pts"].tolist()
        mean_pts = np.mean(pts)
        signed = mean_pts > 0
        res = block_bootstrap_mean(pts, min(3, len(pts)))
        sig = res.p_value < 0.05
        n_signed += int(signed)
        n_significant += int(sig)
        results.append({"group_a": a, "group_b": b, "n": len(pts), "mean": mean_pts,
                         "p": res.p_value, "signed": signed, "significant": sig})
        print(f"  groups({a},{b}): n={len(pts):2d} mean={mean_pts:+7.1f} p={res.p_value:.3f} "
              f"{'SIGNED' if signed else 'wrong-sign'} {'SIG' if sig else ''}", flush=True)

    out = pd.DataFrame(results)
    out.to_csv("reports/_mbo_cache/d2n_cpcv_results.csv", index=False)

    print(f"\n{'='*60}")
    print(f"CPCV SUMMARY: {n_signed}/{len(paths)} correctly signed ({100*n_signed/len(paths):.1f}%), "
          f"{n_significant}/{len(paths)} also individually significant ({100*n_significant/len(paths):.1f}%)")
    print(f"{'='*60}")
    print("\nFor comparison, this project's own prior CPCV records:")
    print("  MNQ_CAA1:  26/28 signed (92.9%),  2/28 significant (7.1%)")
    print("  XAUUSD_ARLB1: 28/28 signed (100%), 13/28 significant (46.4%)")
    print("  MNQ_SMBR1: 28/28 signed (100%), 28/28 significant (100%) -- later found BLOCKED for a lookahead flaw")
    print("  MNQ_MDEHV1 (multi-day HIGH-vol): 10/10 signed (100%), 4/10 significant (40%)")


if __name__ == "__main__":
    main()
