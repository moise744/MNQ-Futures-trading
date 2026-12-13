"""Phase 10 -- Hypothesis JJJ CPCV path-stability check on the DEV BLOCK.
Diagnostic, NOT logged against the variant budget.
"""
from __future__ import annotations

from datetime import date
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
N_GROUPS = 8
DOLLAR_PATH = Path(__file__).resolve().parent / ".." / "data" / "external_macro" / "fred_dtwexbgs.csv"


def load_dollar() -> pd.Series:
    d = pd.read_csv(DOLLAR_PATH, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")["DTWEXBGS"], errors="coerce").dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print(f"Loading MNQ dev block {DEV_START} -> {DEV_END}...")
    minute = load_continuous_front_month(start=DEV_START, end=DEV_END, roll_adjust=True)
    daily = minute.resample("1D").agg({"close": "last"}).dropna().reset_index()
    daily.columns = ["date", "close"]
    if daily["date"].dt.tz is None:
        daily["date"] = daily["date"].dt.tz_localize("UTC")
    daily["date"] = daily["date"].dt.normalize()

    dollar = load_dollar()
    d_df = dollar.to_frame(name="dollar")
    d_df["date"] = d_df.index.normalize()

    merged = pd.merge(daily, d_df[["date", "dollar"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["dollar_change"] = merged["dollar"].diff()
    merged["mnq_return"] = merged["close"].diff()
    subset = merged.dropna(subset=["dollar_change", "mnq_return"]).reset_index(drop=True)
    print(f"n={len(subset)}")

    pooled = block_bootstrap_correlation(subset["dollar_change"].tolist(), subset["mnq_return"].tolist(),
                                          block_size=1, n_bootstrap=2000, seed=0)
    print(f"Reference (pooled dev block): n={pooled.n_observations}  r={pooled.point_estimate:+.4f}  p={pooled.p_value:.4f}")

    group_ids = np.array_split(np.arange(len(subset)), N_GROUPS)
    paths = list(combinations(range(N_GROUPS), 2))
    print(f"\nC({N_GROUPS},2) = {len(paths)} combinatorial test paths\n")

    results = []
    for path_groups in paths:
        idx = np.concatenate([group_ids[g] for g in path_groups])
        path_data = subset.iloc[idx]
        if len(path_data) < 10:
            continue
        res = block_bootstrap_correlation(path_data["dollar_change"].tolist(), path_data["mnq_return"].tolist(),
                                           block_size=1, n_bootstrap=500, seed=0)
        results.append({"groups": path_groups, "n": len(path_data), "r": res.point_estimate, "p": res.p_value})

    res_df = pd.DataFrame(results)
    print("=" * 70)
    print("PATH-LEVEL DISTRIBUTION")
    print("=" * 70)
    print(f"  Mean r:   {res_df['r'].mean():+.4f}")
    print(f"  Median r: {res_df['r'].median():+.4f}")
    print(f"  Std dev:  {res_df['r'].std():.4f}")
    print(f"  Min/Max:  {res_df['r'].min():+.4f} / {res_df['r'].max():+.4f}")
    print(f"  Paths r < 0 (correct sign, since prediction is NEGATIVE): {(res_df['r']<0).sum()}/{len(res_df)} "
          f"({100*(res_df['r']<0).mean():.1f}%)")
    print(f"  Paths p<0.05 AND r<0: {((res_df['p']<0.05)&(res_df['r']<0)).sum()}/{len(res_df)} "
          f"({100*((res_df['p']<0.05)&(res_df['r']<0)).mean():.1f}%)")
    print(f"  Paths r > 0 (wrong-signed): {(res_df['r']>0).sum()}/{len(res_df)}")


if __name__ == "__main__":
    main()
