"""
D2N -- sub-population concentration check (descriptive, reusing cached data).

Question: does D2N's own edge concentrate in a specific day-of-week, month,
or distance-below-value-area-low -- or is it reasonably spread out? This is
NOT a hunt for a sub-population that improves the edge (Part I Sec.12's own
anti-post-hoc-rescue discipline) -- every cut is reported, none is selected
or adopted as a refined rule.

Reuses:
  - reports/_mbo_cache/d2n_2020_2026_oos_test.csv (breakdown_date, entry_date,
    clv, gross_pts, period -- the 36-trade D2N population, already computed)
  - reports/_mbo_cache/hs_profile_2020.parquet / hs_profile_2026.parquet
    (date_only, close, prior_val, atr -- the daily profile D2N's own signal
    was built from)

No new MBO extraction.
"""
import pandas as pd
import numpy as np
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_difference


def self_test():
    """Verify the distance-below-VAL and weekday/month derivation on a tiny synthetic frame."""
    prof = pd.DataFrame({
        "date_only": ["2024-01-01", "2024-01-02"],  # Mon, Tue
        "close": [100.0, 90.0],
        "prior_val": [110.0, 110.0],
        "atr": [10.0, 10.0],
    })
    trades = pd.DataFrame({
        "breakdown_date": ["2024-01-01", "2024-01-02"],
        "gross_pts": [5.0, -5.0],
    })
    merged = build_merged(trades, prof)
    assert abs(merged.loc[0, "dist_below_val_pt"] - 10.0) < 1e-9, merged
    assert abs(merged.loc[1, "dist_below_val_pt"] - 20.0) < 1e-9, merged
    assert abs(merged.loc[0, "dist_below_val_atr"] - 1.0) < 1e-9, merged
    assert abs(merged.loc[1, "dist_below_val_atr"] - 2.0) < 1e-9, merged
    assert merged.loc[0, "weekday"] == "Monday", merged
    assert merged.loc[1, "weekday"] == "Tuesday", merged
    assert merged.loc[0, "month"] == 1, merged
    print("Self-test passed.")


def build_merged(trades: pd.DataFrame, profile: pd.DataFrame) -> pd.DataFrame:
    prof = profile.copy()
    prof["date_only"] = pd.to_datetime(prof["date_only"]).dt.strftime("%Y-%m-%d")
    t = trades.copy()
    t["breakdown_date"] = pd.to_datetime(t["breakdown_date"]).dt.strftime("%Y-%m-%d")
    m = t.merge(
        prof[["date_only", "close", "prior_val", "atr"]],
        left_on="breakdown_date", right_on="date_only", how="left",
    )
    m["dist_below_val_pt"] = m["prior_val"] - m["close"]
    m["dist_below_val_atr"] = m["dist_below_val_pt"] / m["atr"]
    dt = pd.to_datetime(m["breakdown_date"])
    m["weekday"] = dt.dt.day_name()
    m["month"] = dt.dt.month
    return m


def main():
    self_test()

    trades = pd.read_csv("reports/_mbo_cache/d2n_2020_2026_oos_test.csv")
    prof_2020 = pd.read_parquet("reports/_mbo_cache/hs_profile_2020.parquet")
    prof_2026 = pd.read_parquet("reports/_mbo_cache/hs_profile_2026.parquet")
    profile = pd.concat([prof_2020, prof_2026], ignore_index=True)

    merged = build_merged(trades, profile)
    n_missing = merged["prior_val"].isna().sum()
    print(f"n trades = {len(merged)}, n missing prior_val match = {n_missing}")
    merged = merged.dropna(subset=["dist_below_val_pt"]).reset_index(drop=True)

    print("\n=== 1. Day-of-week breakdown (breakdown-day weekday) ===")
    print(f"{'weekday':<12}{'n':>4}{'mean_pt':>10}{'win%':>8}")
    for wd in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]:
        sub = merged[merged["weekday"] == wd]
        if len(sub) == 0:
            continue
        win = (sub["gross_pts"] > 0).mean() * 100
        print(f"{wd:<12}{len(sub):>4}{sub['gross_pts'].mean():>10.2f}{win:>8.1f}")

    print("\n=== 2. Month breakdown (breakdown-day month) ===")
    print(f"{'month':<8}{'n':>4}{'mean_pt':>10}{'win%':>8}")
    for mo in range(1, 13):
        sub = merged[merged["month"] == mo]
        if len(sub) == 0:
            continue
        win = (sub["gross_pts"] > 0).mean() * 100
        print(f"{mo:<8}{len(sub):>4}{sub['gross_pts'].mean():>10.2f}{win:>8.1f}")

    print("\n=== 3. Distance below VAL (in ATR units, terciled within full pooled sample) ===")
    merged["dist_tercile"] = pd.qcut(merged["dist_below_val_atr"], 3, labels=["SHALLOW", "MID", "DEEP"])
    for lab in ["SHALLOW", "MID", "DEEP"]:
        sub = merged[merged["dist_tercile"] == lab]
        win = (sub["gross_pts"] > 0).mean() * 100
        print(f"{lab:<10} n={len(sub):>3}  mean={sub['gross_pts'].mean():>8.2f}pt  win%={win:>5.1f}  "
              f"dist_atr range=[{sub['dist_below_val_atr'].min():.2f}, {sub['dist_below_val_atr'].max():.2f}]")

    print("\n=== 4. Continuous correlation: distance-below-VAL (ATR units) vs gross_pts ===")
    res = block_bootstrap_correlation(
        list(merged["dist_below_val_atr"].values), list(merged["gross_pts"].values), block_size=3, n_bootstrap=5000
    )
    print(f"corr={res.point_estimate:.4f}  p={res.p_value:.4f}  95% CI=[{res.ci_low:.4f}, {res.ci_high:.4f}]  n={len(merged)}")

    print("\n=== 5. DEEP vs SHALLOW difference (block bootstrap) ===")
    deep = list(merged[merged["dist_tercile"] == "DEEP"]["gross_pts"].values)
    shallow = list(merged[merged["dist_tercile"] == "SHALLOW"]["gross_pts"].values)
    res2 = block_bootstrap_difference(deep, shallow, block_size_a=3, block_size_b=3, n_bootstrap=5000)
    print(f"DEEP-SHALLOW diff={res2.point_estimate:.2f}pt  p={res2.p_value:.4f}  95% CI=[{res2.ci_low:.2f}, {res2.ci_high:.2f}]")

    merged.to_csv("reports/_mbo_cache/d2n_subpopulation_concentration.csv", index=False)
    print("\nSaved reports/_mbo_cache/d2n_subpopulation_concentration.csv")


if __name__ == "__main__":
    main()
