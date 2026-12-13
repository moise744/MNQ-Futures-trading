"""Phase 8 diagnostic -- characterize what actually happens INTRADAY (RTH
only, 09:30-16:00 ET -- explicitly excluding overnight/Globex hours per
the owner's own "during the day, not night" instruction) during H_S's
5-trading-day holding window, before designing any new execution rule on
top of it.

**Rebuilt 2026-08-13 to use the FULLY CORRECTED trading-day construction**
(`scripts/phase8_hypothesis_s_full_correction_retest.py`'s
`build_fully_corrected_profile`: Sunday-evening + 3 confirmed holiday-
evening slivers merged forward into the next real trading day; Good
Friday and the two disclosed exceptions left alone), matching the final,
fully-verified re-validation
(`reports/PHASE8_HYPOTHESIS_S_SUNDAY_CONTAMINATION_CRITICAL_FINDING.md`).
The original version of this script grouped bars by plain NY-local date
with no merge at all -- Sunday's real, substantial (~358-bar) evening
session still formed its own spurious "trading day" between Friday and
Monday, the same underlying bug this whole investigation exists to fix,
just not the UTC-date variant. Every number below is now built on the
signal-day sequence and event list the corrected core re-test actually
uses (n=141, mean +65.81pt, p=0.0560), not the earlier n=171 or n=145
figures this diagnostic originally reported.

Does NOT change H_S's own signal definition, entry rule, or holding
period in any way -- this is pure descriptive characterization of the
mechanism's own intraday structure, the necessary first step before
building a well-motivated (not manufactured) lower-timeframe execution
enhancement, per the owner's own explicit "study it well" / "try all to
see" instruction and the multi-timeframe research design RESEARCH_RULES.md 0.16
and the owner's standing directive both call for.

Diagnostic, not logged against the variant budget (same convention as the
other Phase 8 follow-ups this project has already run).
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT
from scripts.phase8_hypothesis_s_full_correction_retest import build_fully_corrected_profile

MIN_GAP = 5
HOLD_DAYS = 5
RTH_START = time(9, 30)
RTH_END = time(16, 0)
N_TOD_BUCKETS = 13  # 30-minute buckets across the 6.5-hour RTH session


def build_signal_events(profile: pd.DataFrame) -> pd.DataFrame:
    """Identical construction to the final, fully-verified corrected H_S re-test
    (`phase8_hypothesis_s_full_correction_retest.py`) -- `profile` already has
    date_only/val/close columns from `build_fully_corrected_profile`."""
    profile = profile.copy()
    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]
    raw_sample = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    profile_idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw_sample["row_idx"] = raw_sample["date_only"].map(profile_idx_by_date)
    selected_rows, last_taken_idx = [], -np.inf
    for _, row in raw_sample.iterrows():
        if row["row_idx"] - last_taken_idx >= MIN_GAP:
            selected_rows.append(row)
            last_taken_idx = row["row_idx"]
    eff_sample = pd.DataFrame(selected_rows).reset_index(drop=True)
    eff_sample["signal_row_idx"] = eff_sample["row_idx"].astype(int)
    return eff_sample


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()
    ny_index = minute.index.tz_convert("America/New_York")
    minute["ny_date"] = ny_index.date
    minute["ny_time"] = ny_index.time

    profile = build_fully_corrected_profile(minute)
    eff_sample = build_signal_events(profile)
    print(f"Effective H_S signal events (FULLY CORRECTED construction): {len(eff_sample)} "
          f"(matches the final verified re-validation's n=141)\n")

    all_trading_dates = list(profile["date_only"])
    date_to_pos = {d: i for i, d in enumerate(all_trading_dates)}

    # RTH-only bars, indexed for fast per-day slicing.
    rth = minute[(minute["ny_time"] >= RTH_START) & (minute["ny_time"] < RTH_END)].copy()
    rth_by_date = {d: g.sort_index() for d, g in rth.groupby("ny_date")}

    day_stats = {k: [] for k in range(1, HOLD_DAYS + 1)}
    tod_returns = {k: [[] for _ in range(N_TOD_BUCKETS)] for k in range(1, HOLD_DAYS + 1)}

    skipped_missing_rth = 0
    for _, row in eff_sample.iterrows():
        signal_pos = row["signal_row_idx"]
        entry_close = row["close"]  # close of the signal day = H_S entry price
        prior_close = entry_close
        for k in range(1, HOLD_DAYS + 1):
            pos = signal_pos + k
            if pos >= len(all_trading_dates):
                break  # genuinely past the end of the sample -- correct to stop here
            d = all_trading_dates[pos]
            if d not in rth_by_date or len(rth_by_date.get(d, [])) < 30:
                # A single day's RTH bars missing/incomplete (holiday, data gap) -- skip
                # JUST this day, keep processing the remaining hold-days for this event.
                # (Originally used `break` here, which silently truncated every later
                # hold-day for the event too -- a real bug caught before trusting the
                # day-4/day-5 statistics, which had suspiciously small sample sizes.)
                skipped_missing_rth += 1
                continue
            day_bars = rth_by_date[d]
            day_open = day_bars["open"].iloc[0]
            day_close = day_bars["close"].iloc[-1]
            day_high = day_bars["high"].max()
            day_low = day_bars["low"].min()
            overnight_ret = day_open - prior_close
            rth_ret = day_close - day_open
            rth_range = day_high - day_low
            day_stats[k].append({
                "overnight_ret": overnight_ret, "rth_ret": rth_ret, "rth_range": rth_range,
                "net_ret": overnight_ret + rth_ret,
            })
            # Time-of-day cumulative-return profile, binned into N_TOD_BUCKETS across the RTH session.
            closes = day_bars["close"].to_numpy()
            n = len(closes)
            for b in range(N_TOD_BUCKETS):
                idx = min(int((b + 1) / N_TOD_BUCKETS * (n - 1)), n - 1)
                tod_returns[k][b].append(closes[idx] - day_open)
            prior_close = day_close

    print("=" * 78)
    print("DAY-BY-DAY DECOMPOSITION (mean across all events, RTH-only per CME cash-session hours)")
    print("=" * 78)
    print(f"(days skipped for missing/incomplete RTH data, e.g. holidays: {skipped_missing_rth} "
          f"out of {len(eff_sample) * HOLD_DAYS} event-days -- each skip affects only that one day, not "
          f"later hold-days for the same event, per the fix above)")
    print(f"{'Hold day':<10}{'n':>6}{'Overnight':>12}{'RTH move':>12}{'RTH range':>12}{'Net':>10}{'RTH/Range%':>12}")
    total_net = 0.0
    total_rth = 0.0
    total_overnight = 0.0
    for k in range(1, HOLD_DAYS + 1):
        recs = pd.DataFrame(day_stats[k])
        if len(recs) == 0:
            continue
        mean_on, mean_rth, mean_range, mean_net = (
            recs["overnight_ret"].mean(), recs["rth_ret"].mean(),
            recs["rth_range"].mean(), recs["net_ret"].mean(),
        )
        total_net += mean_net
        total_rth += mean_rth
        total_overnight += mean_on
        pct = abs(mean_rth) / mean_range * 100 if mean_range else float("nan")
        print(f"day {k:<6}{len(recs):>6}{mean_on:>12.2f}{mean_rth:>12.2f}{mean_range:>12.2f}{mean_net:>10.2f}{pct:>11.1f}%")
    print(f"\nSum across 5 days: overnight={total_overnight:+.2f}  RTH={total_rth:+.2f}  "
          f"net={total_overnight+total_rth:+.2f}")
    print(f"Share of net 5-day move from RTH (day) sessions: {total_rth/(total_overnight+total_rth)*100:.1f}%")
    print(f"Share of net 5-day move from OVERNIGHT sessions: {total_overnight/(total_overnight+total_rth)*100:.1f}%")

    print("\n" + "=" * 78)
    print("INTRADAY TIME-OF-DAY CUMULATIVE-RETURN PROFILE (mean cumulative move from day's own RTH open)")
    print("=" * 78)
    bucket_minutes = [int((b + 1) / N_TOD_BUCKETS * 390) for b in range(N_TOD_BUCKETS)]  # 390 min in RTH session
    for k in range(1, HOLD_DAYS + 1):
        row_means = [np.mean(tod_returns[k][b]) if tod_returns[k][b] else float("nan") for b in range(N_TOD_BUCKETS)]
        print(f"day {k}: " + "  ".join(f"{m:+.2f}" for m in row_means))
    print("\n(minutes into RTH session at each bucket's right edge): " + "  ".join(str(m) for m in bucket_minutes))
    print("(each row = mean cumulative return from that day's own 09:30 ET open, at 30-min marks through the session)")

    print("\nDiagnostic (Phase 8, intraday characterization). Not logged against the variant budget.")


if __name__ == "__main__":
    main()
