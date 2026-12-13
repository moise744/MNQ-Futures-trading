"""Phase 8 follow-up: exit early once price recovers back to the level the
mechanism's own thesis is actually about (the prior day's Value Area Low
it broke below), instead of always holding the fixed 5-trading-day horizon.

Motivated directly by `PHASE8_HYPOTHESIS_S_DELAYED_CONFIRMATION_ENTRY.md`'s
own finding: H_S's edge is front-loaded into the first post-signal
session, not spread evenly across the 5-day hold. If the mechanism's own
thesis -- price reverts back toward the zone of genuine two-sided
agreement it broke below -- has already been confirmed (price closed back
at or above that level), continuing to hold for the full fixed horizon
risks giving back gains rather than capturing more of them. This tests a
natural exit refinement: exit at the first close >= prior_val (the exact
same level used to define the original signal), or at the fixed 5-day
mark, whichever comes first.

Diagnostic Stage 2 execution-structure engineering on an already-validated
mechanism, not a new Phase 5 hypothesis -- not logged against the variant
budget, same convention as the other Phase 8 follow-ups.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MIN_GAP = 5
MAX_HOLD = 5


def main():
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
    n = len(profile)
    for k in range(1, MAX_HOLD + 1):
        profile[f"close_t{k}"] = np.r_[closes[k:], [np.nan] * k]

    raw_sample = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    profile_idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw_sample["row_idx"] = raw_sample["date_only"].map(profile_idx_by_date)

    selected_rows = []
    last_taken_idx = -np.inf
    for _, row in raw_sample.iterrows():
        if row["row_idx"] - last_taken_idx >= MIN_GAP:
            selected_rows.append(row)
            last_taken_idx = row["row_idx"]
    eff_sample = pd.DataFrame(selected_rows).reset_index(drop=True)
    required_cols = [f"close_t{k}" for k in range(1, MAX_HOLD + 1)]
    eff_sample = eff_sample.dropna(subset=required_cols).reset_index(drop=True)
    print(f"Effective bets with full forward data: {len(eff_sample)}\n")

    eff_sample["baseline_ret"] = eff_sample["close_t5"] - eff_sample["close"]

    early_exit_ret = np.full(len(eff_sample), np.nan)
    early_exit_day = np.full(len(eff_sample), MAX_HOLD, dtype=int)
    for idx, row in eff_sample.iterrows():
        entry = row["close"]
        target = row["prior_val"]
        exit_day = MAX_HOLD
        exit_price = row[f"close_t{MAX_HOLD}"]
        for k in range(1, MAX_HOLD + 1):
            c = row[f"close_t{k}"]
            if c >= target:
                exit_day = k
                exit_price = c
                break
        early_exit_ret[idx] = exit_price - entry
        early_exit_day[idx] = exit_day
    eff_sample["early_exit_ret"] = early_exit_ret
    eff_sample["early_exit_day"] = early_exit_day

    n_early = (eff_sample["early_exit_day"] < MAX_HOLD).sum()
    print(f"Recovered to prior_val before day {MAX_HOLD}: {n_early}/{len(eff_sample)} "
          f"({n_early/len(eff_sample):.1%})")
    print(f"Mean holding period: baseline={MAX_HOLD} (fixed)  early-exit rule={eff_sample['early_exit_day'].mean():.2f} days\n")

    print("=== (a) BASELINE: fixed 5-trading-day hold (already-validated H_S rule) ===")
    r_base = block_bootstrap_mean(eff_sample["baseline_ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"  n={r_base.n_observations}  mean={r_base.point_estimate:+.2f}  p={r_base.p_value:.4f}  "
          f"CI=[{r_base.ci_low:+.2f},{r_base.ci_high:+.2f}]\n")

    print("=== (b) EARLY-EXIT-AT-VAL-RECOVERY: exit at first close >= prior_val, or day 5, whichever first ===")
    r_early = block_bootstrap_mean(eff_sample["early_exit_ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"  n={r_early.n_observations}  mean={r_early.point_estimate:+.2f}  p={r_early.p_value:.4f}  "
          f"CI=[{r_early.ci_low:+.2f},{r_early.ci_high:+.2f}]\n")

    diff = eff_sample["early_exit_ret"] - eff_sample["baseline_ret"]
    r_diff = block_bootstrap_mean(diff.tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"=== Paired difference (early-exit minus baseline, same signals) ===")
    print(f"  mean diff={r_diff.point_estimate:+.2f}  p={r_diff.p_value:.4f}  "
          f"CI=[{r_diff.ci_low:+.2f},{r_diff.ci_high:+.2f}]")

    base_std = eff_sample["baseline_ret"].std(ddof=1)
    early_std = eff_sample["early_exit_ret"].std(ddof=1)
    print(f"\n=== Variance / risk-adjusted comparison ===")
    print(f"  Baseline:   mean={r_base.point_estimate:+.2f}  std={base_std:.2f}  SR/bet={r_base.point_estimate/base_std:.4f}")
    print(f"  Early-exit: mean={r_early.point_estimate:+.2f}  std={early_std:.2f}  SR/bet={r_early.point_estimate/early_std:.4f}")

    print("\nDiagnostic (Phase 8 follow-up, Stage 2 exit-structure engineering on an already-validated "
          "mechanism). Not logged against the variant budget.")


if __name__ == "__main__":
    main()
