"""D2N -- PBO (Probability of Backtest Overfitting) diagnostic, "as-if"
form -- the same disclosed adaptation already used for `MNQ_CAA1` (v22.12)
and `MNQ_MDEHV1`'s own multi-day-HIGH-volume sibling (v22.154): D2N's own
CLV threshold (1/3) was chosen a priori, not by an in-sample search over
competing values, so a literal PBO does not strictly apply -- this asks
"if selection HAD occurred across the already-swept CLV-threshold family
(`reports/MBO_D2N_ROBUSTNESS_SWEEP.md`), how susceptible would it have
been to picking a variant that looks good in-sample but performs worse
out-of-sample."

Regenerates full per-trade data (not just summary stats) for the 5 CLV
thresholds already swept, entry bar fixed at the original 29 (~10:00 ET
-- the robustness sweep already showed entry-bar choice barely matters,
so only the CLV dimension is varied here to keep this tractable).
"""
from __future__ import annotations

import sys
from datetime import date
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_daytrading_family import rth_days
from scripts.hs_combined_design_audit import build_signals

CLV_THRESHOLDS = [0.25, 0.30, 1 / 3, 0.40, 0.50]
ENTRY_BAR = 29
N_GROUPS = 6


def qualifying_rows(profile: pd.DataFrame, clv_thr: float) -> pd.DataFrame:
    p = profile.dropna(subset=["prior_val", "atr"]).copy()
    p["below"] = p["close"] < p["prior_val"]
    rng = p["high"] - p["low"]
    p["clv"] = np.where(rng > 0, (p["close"] - p["low"]) / rng, np.nan)
    return p[p["below"] & (p["clv"] > clv_thr)].copy()


def main():
    print("Loading 2020 (OHLCV) and 2026 (cached MBO-reconstructed) profiles...", flush=True)
    minute_2020 = load_continuous_front_month(start=date(2020, 1, 1), end=date(2020, 12, 31))
    profile_2020 = build_corrected_ohlc_profile(minute_2020)
    _, profile_2020 = build_signals(profile_2020)
    days_2020 = rth_days(minute_2020)
    all_dates_2020 = sorted(profile_2020["date_only"].tolist())

    profile_2026 = pd.read_parquet("reports/_mbo_cache/hs_profile_2026.parquet")
    profile_2026_only = profile_2026[profile_2026["date_only"] >= date(2026, 1, 1)]
    all_dates_2026 = sorted(profile_2026["date_only"].tolist())

    def entry_exit_2020(d):
        g = days_2020.get(d)
        if g is None or len(g) <= ENTRY_BAR:
            return None
        return float(g["close"].iloc[ENTRY_BAR]), float(g["close"].iloc[-1])

    # 2026 entry/exit prices already exist for the ORIGINAL clv>1/3 population
    # (reports/_mbo_cache/d2n_2020_2026_oos_test.csv) -- reuse directly by
    # breakdown_date so no fresh MBO file loading is needed for this check.
    known_2026 = pd.read_csv("reports/_mbo_cache/d2n_2020_2026_oos_test.csv", parse_dates=["breakdown_date"])
    known_2026["breakdown_date"] = known_2026["breakdown_date"].dt.date
    known_2026_2020 = pd.read_csv("reports/_mbo_cache/d2n_2020_2026_oos_test.csv", parse_dates=["breakdown_date"])
    entry_exit_2026_cache = {
        (row["breakdown_date"]): (row["entry"], row["exit"])
        for _, row in known_2026.iterrows() if str(row["breakdown_date"]).startswith("2026")
    }

    variants = {}
    for clv_thr in CLV_THRESHOLDS:
        cand_2020 = qualifying_rows(profile_2020, clv_thr)
        cand_2026 = qualifying_rows(profile_2026_only, clv_thr)
        rows = []
        for _, r in cand_2020.iterrows():
            later = [d for d in all_dates_2020 if d > r["date_only"]]
            if not later:
                continue
            ee = entry_exit_2020(later[0])
            if ee is None:
                continue
            entry, exit_ = ee
            rows.append({"breakdown_date": r["date_only"], "gross_pts": exit_ - entry, "period": "2020"})
        for _, r in cand_2026.iterrows():
            bd = r["date_only"]
            if bd not in entry_exit_2026_cache:
                continue   # only breakdown dates already resolved in the original clv>1/3 pull are reusable
            entry, exit_ = entry_exit_2026_cache[bd]
            rows.append({"breakdown_date": bd, "gross_pts": exit_ - entry, "period": "2026"})
        df = pd.DataFrame(rows).sort_values("breakdown_date").reset_index(drop=True)
        variants[clv_thr] = df
        print(f"  clv>{clv_thr:.3f}: n={len(df)} mean={df['gross_pts'].mean():+.1f}", flush=True)

    print(f"\nNote: 2026 rows are limited to breakdown dates already resolved for the original "
          f"clv>1/3 population ({len(entry_exit_2026_cache)} dates) -- looser thresholds' own additional "
          f"2026 candidates are NOT included (would need fresh MBO loading), a disclosed sample restriction "
          f"for this specific diagnostic only.", flush=True)

    # PBO: split the COMMON date range into N_GROUPS chronological groups (using the widest,
    # clv=0.25 variant's own dates as the reference grid, then map each variant onto the same groups
    # by date so all variants share an identical train/test date partition).
    ref_dates = sorted(variants[0.25]["breakdown_date"].unique())
    groups = np.array_split(np.array(ref_dates, dtype=object), N_GROUPS)
    date_to_group = {}
    for gi, grp in enumerate(groups):
        for d in grp:
            date_to_group[d] = gi

    for clv_thr, df in variants.items():
        df["group"] = df["breakdown_date"].map(date_to_group)

    paths = list(combinations(range(N_GROUPS), 2))
    n_splits = len(paths)
    n_overfit = 0
    print(f"\nPBO (as-if): {n_splits} combinatorial splits, {len(CLV_THRESHOLDS)} candidate variants", flush=True)
    best_counts = {clv_thr: 0 for clv_thr in CLV_THRESHOLDS}
    for a, b in paths:
        train_groups = [g for g in range(N_GROUPS) if g not in (a, b)]
        is_best = {}
        for clv_thr, df in variants.items():
            train = df[df["group"].isin(train_groups)]
            is_best[clv_thr] = train["gross_pts"].mean() if len(train) else -np.inf
        best_train_thr = max(is_best, key=is_best.get)
        best_counts[best_train_thr] += 1
        test = variants[best_train_thr]
        test_sub = test[test["group"].isin([a, b])]
        test_mean = test_sub["gross_pts"].mean() if len(test_sub) else np.nan
        overfit = not (test_mean > 0) if not np.isnan(test_mean) else True
        n_overfit += int(overfit)

    pbo = n_overfit / n_splits
    print(f"\nBest-in-training variant selected, by count: {best_counts}")
    print(f"PBO (as-if) = {pbo:.4f} ({n_overfit}/{n_splits})")
    print("\nFor comparison:")
    print("  MNQ_CAA1 as-if PBO: 0.6143 (43/70)")
    print("  XAUUSD_ARLB1 as-if PBO: 0.0000 (0/70)")
    print("  MNQ_MDEHV1 (multi-day HIGH-vol) as-if PBO: 0.6500 (13/20)")


if __name__ == "__main__":
    main()
