"""XAU/USD Phase 10 -- H43/H46 CPCV path-stability check. Implements
EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE10_HYPOTHESIS_H43_CPCV.md`. Adapts the exact
combinatorial-path methodology from `scripts/phase10_hypothesis_s_cpcv_corrected.py`
to this candidate's own correlation-based construction. Diagnostic,
NOT logged against the variant budget, same convention as H_S's own CPCV work.
"""
from __future__ import annotations

import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.xauusd_corpus import load_range, resample

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2022-12-31"
DGS10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dgs10.csv"
DFII10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dfii10.csv"
FIXED_THRESHOLD = 0.0200
N_GROUPS = 8


def load_fred(path: Path, col: str) -> pd.Series:
    d = pd.read_csv(path, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")[col], errors="coerce").ffill().dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print(f"Loading gold {SAMPLE_START} -> {SAMPLE_END} (dev + validation combined, 2023+ holdout untouched)...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    gold_daily = resample(gold_df, "D")[["timestamp", "close"]]

    dgs10 = load_fred(DGS10_PATH, "DGS10").resample("D").last().dropna()
    dfii10 = load_fred(DFII10_PATH, "DFII10").resample("D").last().dropna()
    breakeven = (dgs10 - dfii10).dropna().rename("breakeven")

    gold_daily["date"] = gold_daily["timestamp"].dt.normalize()
    be_df = breakeven.to_frame()
    be_df["date"] = be_df.index.normalize()
    merged = pd.merge(gold_daily, be_df[["date", "breakeven"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["breakeven_change"] = merged["breakeven"].diff()
    merged["gold_return"] = merged["close"].diff()
    valid = merged.dropna(subset=["breakeven_change", "gold_return"]).reset_index(drop=True)

    subset = valid[valid["breakeven_change"].abs() > FIXED_THRESHOLD].sort_values("date").reset_index(drop=True)
    print(f"Qualifying large-move days (fixed threshold {FIXED_THRESHOLD}): n={len(subset)}")

    print("\n" + "=" * 78)
    print("REFERENCE -- pooled correlation, full 2008-2022 period (for comparison)")
    print("=" * 78)
    pooled = block_bootstrap_correlation(subset["breakeven_change"].tolist(), subset["gold_return"].tolist(),
                                          block_size=1, n_bootstrap=2000, seed=0)
    print(f"  n={pooled.n_observations}  r={pooled.point_estimate:+.4f}  p={pooled.p_value:.4f}")

    group_ids = np.array_split(np.arange(len(subset)), N_GROUPS)
    print(f"\n{N_GROUPS} contiguous chronological groups, sizes: {[len(g) for g in group_ids]}")

    paths = list(combinations(range(N_GROUPS), 2))
    print(f"C({N_GROUPS},2) = {len(paths)} combinatorial test paths\n")

    results = []
    for path_groups in paths:
        idx = np.concatenate([group_ids[g] for g in path_groups])
        path_data = subset.iloc[idx]
        if len(path_data) < 10:
            continue
        res = block_bootstrap_correlation(path_data["breakeven_change"].tolist(), path_data["gold_return"].tolist(),
                                           block_size=1, n_bootstrap=500, seed=0)
        results.append({"groups": path_groups, "n": len(path_data), "r": res.point_estimate, "p": res.p_value})

    res_df = pd.DataFrame(results)
    print("=" * 78)
    print("PATH-LEVEL DISTRIBUTION (28 combinatorial 2-group test paths)")
    print("=" * 78)
    print(f"  Mean r across paths:   {res_df['r'].mean():+.4f}")
    print(f"  Median r across paths: {res_df['r'].median():+.4f}")
    print(f"  Std dev of r:          {res_df['r'].std():.4f}")
    print(f"  Min / Max r:           {res_df['r'].min():+.4f} / {res_df['r'].max():+.4f}")
    print(f"  Paths with r > 0:      {(res_df['r'] > 0).sum()}/{len(res_df)} ({100*(res_df['r']>0).mean():.1f}%)")
    print(f"  Paths with p < 0.05 AND r > 0: {((res_df['p']<0.05)&(res_df['r']>0)).sum()}/{len(res_df)} "
          f"({100*((res_df['p']<0.05)&(res_df['r']>0)).mean():.1f}%)")
    print(f"  Paths with r < 0 (wrong-signed): {(res_df['r'] < 0).sum()}/{len(res_df)}")

    print("\n  Full path table:")
    print(res_df.to_string(index=False))


if __name__ == "__main__":
    main()
