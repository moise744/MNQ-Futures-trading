"""Phase 5 -- Hypothesis CC: Weekly Value Area Breakdown -> Fast (1-trading-day-
forward) Reversion. A multi-timeframe extension of H_S (daily Value Area
breakdown -> 5-day reversion), testing whether the same mechanism (an
extreme price rejected by a stale, low-participation reference level)
also leaves a footprint at a coarser reference timeframe (weekly) with a
correspondingly faster reaction horizon (next trading day, not five).

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_CC_PREREGISTRATION.md` -- no definition,
threshold, or decision rule may be changed after seeing output.

Reuses the now-canonical, bug-fixed `build_fully_corrected_profile`
(Sunday/holiday session-boundary construction, verified this session on
H_S) as its trading-day foundation, deliberately avoiding reintroducing
the same construction-bug class in a fresh weekly aggregation.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase8_hypothesis_s_full_correction_retest import build_fully_corrected_profile
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05


def build_weekly_profile(minute: pd.DataFrame) -> pd.DataFrame:
    """Builds the weekly Value Area profile from the corrected daily trading-day
    construction. Each corrected trading day is tagged with its own bars'
    (year, week) via pandas isocalendar, then the week's full 1-minute
    close/volume distribution is fed to compute_value_area."""
    m = minute.copy()
    ny_index = m.index.tz_convert("America/New_York")
    ny_date = ny_index.date
    ny_weekday = ny_index.to_series(index=m.index).dt.weekday.to_numpy()

    # Identical Sunday/holiday merge logic as build_fully_corrected_profile, reused here to
    # tag every 1-minute bar with its own CORRECTED trading_date (not just the daily profile
    # rows) -- needed because weekly aggregation must group raw bars, not just daily closes.
    from scripts.phase8_hypothesis_s_full_correction_retest import HOLIDAY_MERGE_DATES
    adjusted_date = np.array(ny_date, dtype=object)
    for i in np.where(ny_weekday == 6)[0]:
        adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    for i in range(len(adjusted_date)):
        if ny_date[i] in HOLIDAY_MERGE_DATES:
            adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    m["trading_date"] = adjusted_date

    trading_dates_ts = pd.to_datetime(m["trading_date"])
    iso = trading_dates_ts.dt.isocalendar()
    m["iso_year"] = iso["year"].to_numpy()
    m["iso_week"] = iso["week"].to_numpy()

    # Daily closes (last bar per corrected trading day) -- needed for first-day-of-week close
    # and the 1-day-forward target.
    daily_close = m.groupby("trading_date")["close"].last().sort_index()
    daily_dates = list(daily_close.index)

    weekly_records = []
    for (yr, wk), g in m.groupby(["iso_year", "iso_week"]):
        if len(g) < 30:
            continue
        poc, vah, val = compute_value_area(g["close"].to_numpy(), g["volume"].to_numpy(), BUCKET_SIZE, VALUE_AREA_PCT)
        if poc is None:
            continue
        week_trading_dates = sorted(g["trading_date"].unique())
        first_day = week_trading_dates[0]
        weekly_records.append({
            "iso_year": yr, "iso_week": wk, "val": val,
            "first_day": first_day, "first_day_close": daily_close.loc[first_day],
            "n_trading_days": len(week_trading_dates),
        })
    weekly = pd.DataFrame(weekly_records).sort_values(["iso_year", "iso_week"]).reset_index(drop=True)
    return weekly, daily_close, daily_dates


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))

    weekly, daily_close, daily_dates = build_weekly_profile(minute)
    print(f"Total weekly-profile rows: {len(weekly)}")

    weekly["prior_val"] = weekly["val"].shift(1)
    weekly["breakdown"] = weekly["first_day_close"] < weekly["prior_val"]

    date_to_pos = {d: i for i, d in enumerate(daily_dates)}
    events = weekly[weekly["breakdown"] == True].dropna(subset=["prior_val"]).copy()
    events["first_day_pos"] = events["first_day"].map(date_to_pos)

    fwd_rets = []
    overlap_check = []
    for _, row in events.iterrows():
        pos = row["first_day_pos"]
        if pos + 1 >= len(daily_dates):
            fwd_rets.append(np.nan)
            continue
        fwd_ret = daily_close.iloc[pos + 1] - row["first_day_close"]
        fwd_rets.append(fwd_ret)
        overlap_check.append((pos, pos + 1))
    events["fwd_ret_1d"] = fwd_rets
    events = events.dropna(subset=["fwd_ret_1d"]).reset_index(drop=True)

    # Verify no two bets' label windows overlap, per the pre-registration's own stated check.
    windows = sorted(overlap_check)
    overlaps = sum(1 for i in range(1, len(windows)) if windows[i][0] <= windows[i - 1][1])
    print(f"Raw breakdown signal events: {len(events)}; overlapping label-window pairs: {overlaps} "
          f"(expected 0, given >=5-trading-day gaps between consecutive weeks' first days vs a 1-day horizon)")

    print(f"\nEffective bets: {len(events)}")

    res = block_bootstrap_mean(events["fwd_ret_1d"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA and res.point_estimate > 0
    material = res.point_estimate > MATERIALITY_FLOOR
    supported = significant and material

    print("\n" + "=" * 78)
    print("HYPOTHESIS CC RESULT: Weekly VA breakdown -> 1-trading-day-forward reversion")
    print("=" * 78)
    print(f"n={len(events)}, mean={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_CC {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    print("\n=== Regime breakdown (descriptive) ===")
    events2 = events.copy()
    events2["year"] = events2["iso_year"]
    for yr in sorted(events2["year"].unique()):
        sy = events2[events2["year"] == yr]
        if len(sy) < 5:
            print(f"  {yr}: n={len(sy)} (too few for a separate test)")
            continue
        res_y = block_bootstrap_mean(sy["fwd_ret_1d"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(sy)}, mean={res_y.point_estimate:+.2f}, p={res_y.p_value:.4f}")

    trial = log_trial(
        hypothesis_id="H_CC_weekly_value_area_breakdown_1d_reversion",
        description="Multi-timeframe extension of H_S: weekly Value Area breakdown (first trading day of a "
                    "week closes below prior week's VAL) predicts a FAST (1-trading-day-forward) reversion, "
                    "not H_S's own 5-day daily-level horizon -- mechanism-derived horizon choice, not arbitrary",
        parameters={"bucket_size": BUCKET_SIZE, "value_area_pct": VALUE_AREA_PCT,
                    "materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA, "horizon_trading_days": 1},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(events),
        sharpe_ratio=None,
        return_series=events["fwd_ret_1d"].tolist(),
        return_series_horizon="1d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
