"""Phase 8 -- Stage 2 strategy engineering for Hypothesis S (SUPPORTED,
`PHASE5_HYPOTHESIS_S_RESULTS.md`): holding period, stop methodology,
position sizing, derived from the validated mechanism itself, per
RESEARCH_RULES.md 0.1/0.2/0.14 -- never an arbitrary distance chosen to fit a
target account size.

Holding period: already fixed at 5 trading days by H_S's own pre-registered
construction -- not re-derived here, reused as-is.

Stop methodology, derived from the mechanism (not assumed): H_S's thesis is
that a close below the prior session's Value Area Low is an UNCONFIRMED
probe that gets rejected/bought back. The natural invalidation condition --
the observable fact that means "the reason I entered is no longer true" --
is if price makes a NEW, DEEPER low than the breakout day's own session
low: that would mean the breakdown continued (confirmed), not that it was
rejected. Candidate stop: breakout day's own session low, minus one bucket
(5.0 points) of noise buffer (consistent with this project's own Value Area
bucket granularity, not an arbitrary extra number).

This script checks how that stop would have interacted with H_S's own 171
effective bets (would it have been hit before the 5-day exit? what would
net P&L have looked like with it in place vs. the pure fixed-hold result
already tested?), then derives the resulting position-sizing arithmetic at
several illustrative capital levels -- an OUTPUT of the mechanism's own
stop distance, per RESEARCH_RULES.md 0.1/0.14's v16.0 capital-neutral-until-Stage-2
principle, not a precondition.

Diagnostic/strategy-engineering work, not a new Phase 5 accept/reject
trial -- not logged against the variant budget (already at its declared
45-trial ceiling, plus 2 follow-up trials 46).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MIN_GAP = 5
STOP_BUFFER_POINTS = 5.0  # one Value Area bucket, not an arbitrary number
POINT_VALUE_USD = 2.0  # MNQ: $0.50/tick, 4 ticks/point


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
        records.append({"date_only": day, "val": val, "close": g["close"].iloc[-1], "low": g["low"].min()})
    profile = pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)
    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]

    lows = profile["low"].to_numpy()
    closes = profile["close"].to_numpy()

    # 5-day-forward MINIMUM low (for max-adverse-excursion / stop-hit checking) and the day+5 close (exit).
    fwd_min_low = np.full(len(profile), np.nan)
    fwd_exit_close = np.full(len(profile), np.nan)
    for i in range(len(profile) - 5):
        fwd_min_low[i] = lows[i + 1:i + 6].min()
        fwd_exit_close[i] = closes[i + 5]
    profile["fwd_min_low_5d"] = fwd_min_low
    profile["fwd_exit_close_5d"] = fwd_exit_close
    profile["fwd_ret_5d"] = profile["fwd_exit_close_5d"] - profile["close"]

    raw_sample = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    profile_idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw_sample["row_idx"] = raw_sample["date_only"].map(profile_idx_by_date)

    selected_rows = []
    last_taken_idx = -np.inf
    for _, row in raw_sample.iterrows():
        if row["row_idx"] - last_taken_idx >= MIN_GAP:
            selected_rows.append(row)
            last_taken_idx = row["row_idx"]
    eff_sample = pd.DataFrame(selected_rows).reset_index(drop=True).dropna(subset=["fwd_ret_5d", "fwd_min_low_5d"])
    print(f"Effective bets with full stop-interaction data: {len(eff_sample)}\n")

    eff_sample["stop_level"] = eff_sample["low"] - STOP_BUFFER_POINTS
    eff_sample["stop_distance_pts"] = eff_sample["close"] - eff_sample["stop_level"]
    eff_sample["would_be_stopped"] = eff_sample["fwd_min_low_5d"] <= eff_sample["stop_level"]

    print("=== Stop distance (entry close to breakout-day-low minus 1 bucket) ===")
    print(eff_sample["stop_distance_pts"].describe().round(2).to_string())

    stopped = eff_sample[eff_sample["would_be_stopped"]]
    not_stopped = eff_sample[~eff_sample["would_be_stopped"]]
    print(f"\n=== Stop-interaction check ===")
    print(f"Bets that would have been stopped out before day+5: {len(stopped)} ({len(stopped)/len(eff_sample):.1%})")
    print(f"Bets that reached day+5 without being stopped: {len(not_stopped)} ({len(not_stopped)/len(eff_sample):.1%})")

    if len(stopped) > 0:
        print(f"\nOf the {len(stopped)} stopped-out bets: mean actual fwd_ret_5d (no stop) would have been "
              f"{stopped['fwd_ret_5d'].mean():+.2f} pts (i.e. what the stop would have prevented/missed)")
        print(f"  {(stopped['fwd_ret_5d'] > 0).mean():.1%} of stopped-out bets actually finished positive by "
              f"day+5 anyway (a stop-out that would have been premature)")
    print(f"\nOf the {len(not_stopped)} non-stopped bets: mean fwd_ret_5d = {not_stopped['fwd_ret_5d'].mean():+.2f} pts")

    # Simulated P&L WITH the stop in place: stopped bets realize (stop_level - close), others realize fwd_ret_5d.
    eff_sample["pnl_with_stop"] = np.where(
        eff_sample["would_be_stopped"], -eff_sample["stop_distance_pts"], eff_sample["fwd_ret_5d"]
    )
    print(f"\n=== Net effect of adding this stop vs. the pure fixed-hold result ===")
    print(f"No-stop mean (already reported in H_S): {eff_sample['fwd_ret_5d'].mean():+.2f} pts")
    print(f"With-stop mean: {eff_sample['pnl_with_stop'].mean():+.2f} pts")
    print(f"With-stop worst single trade: {eff_sample['pnl_with_stop'].min():+.2f} pts "
          f"(no-stop worst single trade: {eff_sample['fwd_ret_5d'].min():+.2f} pts)")

    print("\n=== Position sizing, derived from the mechanism's own stop distance (RESEARCH_RULES.md 0.1/0.14) ===")
    median_stop_pts = eff_sample["stop_distance_pts"].median()
    print(f"Median stop distance: {median_stop_pts:.2f} pts = ${median_stop_pts * POINT_VALUE_USD:.2f}/contract")
    for capital, risk_pct in [(400, 0.03), (2000, 0.03), (10000, 0.02)]:
        risk_budget = capital * risk_pct
        contracts = risk_budget / (median_stop_pts * POINT_VALUE_USD)
        print(f"  ${capital} capital @ {risk_pct:.0%} risk/trade = ${risk_budget:.2f} budget -> "
              f"{contracts:.2f} contracts at the median stop distance "
              f"({'>= 1, tradeable' if contracts >= 1 else '< 1, NOT tradeable at 1-contract minimum'})")

    print("\nDiagnostic/strategy-engineering (Phase 8, Stage 2). Not logged against the variant budget.")


if __name__ == "__main__":
    main()
