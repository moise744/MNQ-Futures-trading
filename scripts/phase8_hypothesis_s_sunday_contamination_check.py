"""Phase 8 -- CRITICAL diagnostic: does H_S's own original signal
construction (grouping 1-minute bars by raw UTC calendar date,
`minute.index.date`, exactly as in `scripts/hypothesis_s_value_area_breakdown_5d.py`
and every other H_S script) accidentally treat Sunday's brief
Globex-reopen session (~60-120 minutes, from 23:00 UTC Sunday onward) as
its own spurious "trading day" -- interspersed between Friday and Monday
in the sequential day index used both to (a) define `prior_val` (the
signal's own breakout threshold) and (b) count the 5-day forward hold?

Discovered while building a NEW intraday-characterization diagnostic
(`phase8_hypothesis_s_intraday_characterization.py`) at the owner's own
request to study H_S's mechanism well before adding a lower-timeframe
execution layer -- this is a genuine, unplanned finding about the
ALREADY-VALIDATED H_S construction, not something being searched for,
and is investigated and disclosed in full regardless of outcome, per this
project's own established practice for construction bugs (H10's timezone
bug, H4's sign-gate, etc.).

Diagnostic, not logged against the variant budget, does not itself alter
H_S's own already-reported results (which are not touched or restated as
if unreliable) -- only characterizes the actual size and nature of this
specific issue.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MIN_GAP = 5


def build_original_profile(minute: pd.DataFrame) -> pd.DataFrame:
    """EXACT reproduction of the original H_S construction: groups by raw
    UTC calendar date (`minute.index.date`), no timezone conversion."""
    m = minute.copy()
    m["date_only"] = m.index.date
    records = []
    for day, g in m.groupby("date_only"):
        if len(g) < 30:
            continue
        poc, vah, val = compute_value_area(g["close"].to_numpy(), g["volume"].to_numpy(), BUCKET_SIZE, VALUE_AREA_PCT)
        if poc is None:
            continue
        records.append({"date_only": day, "val": val, "close": g["close"].iloc[-1],
                         "is_sunday_utc": pd.Timestamp(day).weekday() == 6})
    return pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)


def build_corrected_profile(minute: pd.DataFrame) -> pd.DataFrame:
    """CORRECTED construction: groups by NY-local trading date (properly
    merging Sunday evening's Globex reopen into the following Monday's
    session, the standard convention for an instrument with a Sunday-
    evening open -- Sunday itself contributes no independent RTH session
    and should not be its own daily bar)."""
    m = minute.copy()
    ny_index = m.index.tz_convert("America/New_York")
    ny_date = ny_index.date
    ny_weekday = ny_index.to_series(index=m.index).dt.weekday.to_numpy()
    # Sunday-evening Globex bars (NY weekday==6) belong to the FOLLOWING trading day (Monday).
    is_sunday_evening = ny_weekday == 6
    adjusted_date = np.array(ny_date, dtype=object)
    # Shift Sunday-evening bars forward to the next calendar date (Monday, since Sunday evening
    # in NY time is always followed immediately by Monday -- no other weekday sits between).
    for i in np.where(is_sunday_evening)[0]:
        adjusted_date[i] = pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)
        adjusted_date[i] = adjusted_date[i].date()
    m["trading_date"] = adjusted_date
    records = []
    for day, g in m.groupby("trading_date"):
        if len(g) < 30:
            continue
        poc, vah, val = compute_value_area(g["close"].to_numpy(), g["volume"].to_numpy(), BUCKET_SIZE, VALUE_AREA_PCT)
        if poc is None:
            continue
        records.append({"date_only": day, "val": val, "close": g["close"].iloc[-1]})
    return pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)


def signal_events(profile: pd.DataFrame) -> pd.DataFrame:
    profile = profile.copy()
    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]
    raw_sample = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw_sample["row_idx"] = raw_sample["date_only"].map(idx_by_date)
    selected, last = [], -np.inf
    for _, row in raw_sample.iterrows():
        if row["row_idx"] - last >= MIN_GAP:
            selected.append(row)
            last = row["row_idx"]
    return pd.DataFrame(selected).reset_index(drop=True)


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))

    print("\n=== Building ORIGINAL profile (raw UTC-date grouping, exactly as H_S's own scripts do) ===")
    orig = build_original_profile(minute)
    n_sunday_rows = orig["is_sunday_utc"].sum()
    print(f"  Total daily-profile rows: {len(orig)}")
    print(f"  Of which are spurious Sunday-UTC-date rows: {n_sunday_rows}")

    print("\n=== Building CORRECTED profile (NY-date grouping, Sunday-evening bars merged into Monday) ===")
    corr = build_corrected_profile(minute)
    print(f"  Total daily-profile rows: {len(corr)}")

    print("\n=== Signal events under each construction ===")
    orig_events = signal_events(orig)
    corr_events = signal_events(corr)
    print(f"  ORIGINAL construction: {len(orig_events)} effective signal events")
    print(f"  CORRECTED construction: {len(corr_events)} effective signal events")

    # How many original signal days are themselves a Monday (NY-date), where prior_val would
    # have come from the spurious Sunday row instead of Friday's real session?
    orig_events_ny_date = pd.to_datetime(orig_events["date_only"])
    monday_signals = (orig_events_ny_date.dt.weekday == 0).sum()
    print(f"\n  Of the {len(orig_events)} ORIGINAL signal events, {monday_signals} fall on a Monday "
          f"(UTC calendar date) -- for these, `prior_val` was computed from the spurious ~60-120-minute "
          f"Sunday-evening session, not Friday's real full session.")

    # Direct comparison: for Monday signals specifically, what does Sunday's own VAL look like
    # vs. the immediately preceding Friday's VAL (under the corrected, Sunday-merged construction)?
    corr_by_date = corr.set_index("date_only")["val"]
    orig_by_date = orig.set_index("date_only")["val"]
    print("\n=== For Monday signal days: spurious 'Sunday VAL' (used originally) vs. real prior trading day's VAL (corrected) ===")
    diffs = []
    for _, row in orig_events[pd.to_datetime(orig_events["date_only"]).dt.weekday == 0].iterrows():
        mon = row["date_only"]
        sunday_val_used = row["prior_val"]
        # Corrected construction's own prior_val for this same Monday signal day:
        if mon in corr_by_date.index:
            corr_row_idx = corr[corr["date_only"] == mon].index
            if len(corr_row_idx) and corr_row_idx[0] > 0:
                real_prior_val = corr.iloc[corr_row_idx[0] - 1]["val"]
                diffs.append(sunday_val_used - real_prior_val)
    if diffs:
        diffs = pd.Series(diffs)
        print(f"  n={len(diffs)}  mean diff={diffs.mean():+.2f}  std={diffs.std():.2f}  "
              f"min={diffs.min():+.2f}  max={diffs.max():+.2f}")
        print(f"  (points; positive = the spurious Sunday VAL used originally was HIGHER than the real "
              f"prior trading day's VAL, meaning the original breakout threshold was easier/harder to "
              f"trigger depending on sign)")


if __name__ == "__main__":
    main()
