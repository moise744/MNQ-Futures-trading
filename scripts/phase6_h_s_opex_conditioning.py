"""Phase 6 follow-up -- regime/condition discovery on Hypothesis S
(already SUPPORTED): does H_S's own edge behave differently near monthly
options expiration, given the real volatility-compression effect found in
`monthly_opex_evidence_gathering.py` (MNQ's range is measurably wider
before OpEx than after, p=0.0004, n=47 independent events)?

Not a fresh hypothesis test -- H_S is already closed as SUPPORTED on its
own pre-registered terms. This is diagnostic/explanatory work on WHEN the
already-supported mechanism holds, directly analogous to the H1-2022
trend-regime check (disconfirmed) and the CPCV robustness check. Logged
as its own variant per RESEARCH_RULES.md 0.19 since it introduces a new
conditioning filter, not a parameter tweak -- but not against the formal
variant budget (already at its declared ceiling; this is exploratory
Discovery-stage work per 0.20).

Stated hypothesis, not yet tested until now: elevated pre-OpEx volatility
could mean more of H_S's Value Area breakdown signals are genuine noise
(worse quality, weaker reversion) OR could mean the "pinning" dynamic
reinforces H_S's own reversion thesis (stronger reversion). Tested
directly, not assumed in either direction.
"""
from __future__ import annotations

import calendar
from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean, block_bootstrap_difference
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MIN_GAP = 5
NEAR_OPEX_WINDOW = 5  # trading days before/after an OpEx date counts as "near"


def third_fridays(start_year: int, end_year: int) -> list[date]:
    dates = []
    for year in range(start_year, end_year + 1):
        for month in range(1, 13):
            cal = calendar.monthcalendar(year, month)
            fridays = [week[calendar.FRIDAY] for week in cal if week[calendar.FRIDAY] != 0]
            dates.append(date(year, month, fridays[2]))
    return sorted(dates)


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
    eff = pd.DataFrame(selected_rows).reset_index(drop=True).dropna(subset=["fwd_ret_5d"])
    print(f"Effective bets: {len(eff)}\n")

    opex_dates = set(third_fridays(2020, 2023))
    opex_row_indices = sorted(profile_idx_by_date[d] for d in opex_dates if d in profile_idx_by_date)

    def is_near_opex(row_idx: int) -> bool:
        return any(abs(row_idx - oi) <= NEAR_OPEX_WINDOW for oi in opex_row_indices)

    eff["near_opex"] = eff["row_idx"].apply(is_near_opex)
    near = eff[eff["near_opex"]]
    away = eff[~eff["near_opex"]]
    print(f"Near-OpEx bets (within {NEAR_OPEX_WINDOW} trading days): n={len(near)}")
    print(f"Away-from-OpEx bets: n={len(away)}\n")

    res_near = block_bootstrap_mean(near["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    res_away = block_bootstrap_mean(away["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"Near-OpEx: mean={res_near.point_estimate:+.2f} pts, p={res_near.p_value:.4f}, "
          f"CI=[{res_near.ci_low:+.2f},{res_near.ci_high:+.2f}]")
    print(f"Away-from-OpEx: mean={res_away.point_estimate:+.2f} pts, p={res_away.p_value:.4f}, "
          f"CI=[{res_away.ci_low:+.2f},{res_away.ci_high:+.2f}]")

    res_diff = block_bootstrap_difference(near["fwd_ret_5d"].tolist(), away["fwd_ret_5d"].tolist(),
                                           block_size_a=1, block_size_b=1, n_bootstrap=5000, seed=0)
    print(f"\nDifference (near minus away): {res_diff.point_estimate:+.2f}, p={res_diff.p_value:.4f}, "
          f"CI=[{res_diff.ci_low:+.2f},{res_diff.ci_high:+.2f}]")

    print("\nExploratory/diagnostic (Phase 6 regime discovery on an already-SUPPORTED hypothesis). "
          "Not a new accept/reject decision rule. Not logged against the variant budget.")


if __name__ == "__main__":
    main()
