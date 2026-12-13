"""Phase 8 -- CRITICAL re-test: does H_S's own headline result (n=171,
mean=+84.96pt, p=0.0044) survive when the Sunday-contamination bug
(`phase8_hypothesis_s_sunday_contamination_check.py`) is fixed?

This is NOT a new hypothesis, NOT a Phase 5 trial, and NOT a variant
search -- it is a direct, mechanical re-application of H_S's own already-
frozen decision rule (materiality floor, alpha, min bet gap, block-
bootstrap significance test -- IDENTICAL to `scripts/
hypothesis_s_value_area_breakdown_5d.py`) to a corrected trading-day
sequence. The only thing that changes is fixing a data-construction bug
(Sunday's spurious ~60-120-minute Globex reopen session being treated as
its own independent trading day), not any parameter, threshold, or
decision criterion H_S's own validation depended on.

Diagnostic-critical, not logged against the variant budget as a new
trial (it re-tests an already-logged trial's own construction after a bug
fix, the same category as this project's own established practice for
correcting a caught implementation bug before, not after, trusting a
result -- e.g. H10's timezone-conversion fix).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
MIN_GAP = 5


def build_corrected_profile(minute: pd.DataFrame) -> pd.DataFrame:
    m = minute.copy()
    ny_index = m.index.tz_convert("America/New_York")
    ny_date = ny_index.date
    ny_weekday = ny_index.to_series(index=m.index).dt.weekday.to_numpy()
    is_sunday_evening = ny_weekday == 6
    adjusted_date = np.array(ny_date, dtype=object)
    for i in np.where(is_sunday_evening)[0]:
        adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    m["trading_date"] = adjusted_date
    m["close_for_bar"] = m["close"]
    records = []
    for day, g in m.groupby("trading_date"):
        if len(g) < 30:
            continue
        poc, vah, val = compute_value_area(g["close"].to_numpy(), g["volume"].to_numpy(), BUCKET_SIZE, VALUE_AREA_PCT)
        if poc is None:
            continue
        # The "close" for the trading day must be the RTH/regular-session's own close where
        # possible -- but H_S's original construction simply used the whole UTC-date group's
        # last bar. To isolate JUST the Sunday-merge fix (not also silently changing the close
        # definition), this reuses the same "last bar of the (corrected) day-group" convention
        # the original script used -- the corrected day-group already properly ends at the
        # trading day's own Friday-evening/next-Globex-open boundary once Sunday is merged in,
        # so this remains a fair, like-for-like comparison.
        records.append({"date_only": day, "val": val, "close": g["close"].iloc[-1]})
    return pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))

    profile = build_corrected_profile(minute)
    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]

    closes = profile["close"].to_numpy()
    profile["fwd_ret_5d"] = np.r_[closes[5:] - closes[:-5], [np.nan] * 5]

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
    print(f"Raw breakout_down occurrences: {len(raw_sample)}; effective non-overlapping bets (CORRECTED): {len(eff_sample)}\n")

    s = eff_sample.dropna(subset=["fwd_ret_5d"])
    res = block_bootstrap_mean(s["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA and res.point_estimate > 0
    material = res.point_estimate > MATERIALITY_FLOOR
    supported = significant and material

    print("=" * 78)
    print("CORRECTED CONSTRUCTION RESULT (Sunday-merge fix applied, all other rules identical)")
    print("=" * 78)
    print(f"5-day arm (effective bets): n={len(s)}, mean={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_S (corrected) {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    print("\n" + "=" * 78)
    print("SIDE-BY-SIDE COMPARISON")
    print("=" * 78)
    print(f"{'':<20}{'n':>8}{'mean':>10}{'p':>10}")
    print(f"{'ORIGINAL (published)':<20}{171:>8}{84.96:>10.2f}{0.0044:>10.4f}")
    print(f"{'CORRECTED':<20}{len(s):>8}{res.point_estimate:>10.2f}{res.p_value:>10.4f}")

    print("\n=== Regime breakdown (descriptive, matching the original report's own convention) ===")
    s2 = s.copy()
    s2["year"] = pd.to_datetime(s2["date_only"]).dt.year
    for yr in sorted(s2["year"].unique()):
        sy = s2[s2["year"] == yr]
        if len(sy) < 8:
            continue
        res_y = block_bootstrap_mean(sy["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(sy)}, mean={res_y.point_estimate:+.2f}, p={res_y.p_value:.4f}")


if __name__ == "__main__":
    main()
