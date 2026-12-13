"""Budget-free characterization (RESEARCH_RULES.md 0.14/0.20) -- Part 6: does H_ZZZZZ's
own reliability degrade near scheduled macro events (FOMC, CPI, NFP)? Part 4
already found the worst 20 individual days visually clustering around such
dates (a Dec-2024 FOMC surprise, a May-2022 FOMC reaction, the COVID-crash
week, the day before the June-2022 CPI shock) -- this makes that observation
QUANTITATIVE and SYSTEMATIC across the FULL qualifying sample, using this
project's own already-existing, already-verified event calendars
(data/external_macro/fomc_meeting_dates.csv, cpi_release_dates.csv,
nfp_release_dates.csv -- no new data acquisition).

This is purely descriptive (Discovery-phase, RESEARCH_RULES.md 0.20) -- it does NOT
modify H_ZZZZZ's own frozen construction, does NOT test a new hypothesis with
its own dev/validation gates, and does NOT propose a specific exclusion-window
width as a final answer. It exists to determine whether an event-proximity
exclusion filter is well-motivated enough to spend a future formal trial on,
and if so, roughly what exclusion window the data itself suggests. NOT logged
against the (fully exhausted) MNQ variant budget.
"""
from __future__ import annotations

import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from scripts.phase5_hypothesis_zzzzz_total_early_move_low_volume_mnq import build_combined_panel
from scripts.streak_length_reversal_evidence_gathering import build_daily_moves, build_streak_panel
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

FULL_START = date(2020, 1, 1)
FULL_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)
STREAK_THRESHOLD = 3

EVENT_FILES = {
    "FOMC": "data/external_macro/fomc_meeting_dates.csv",
    "CPI": "data/external_macro/cpi_release_dates.csv",
    "NFP": "data/external_macro/nfp_release_dates.csv",
}
EVENT_DATE_COLS = {"FOMC": "fomc_statement_date", "CPI": "release_date", "NFP": "release_date"}


def load_event_dates() -> dict:
    events = {}
    for name, path in EVENT_FILES.items():
        df = pd.read_csv(path, parse_dates=[EVENT_DATE_COLS[name]])
        dates = set(df[EVENT_DATE_COLS[name]].dt.date)
        # Restrict to the relevant window (with padding) for a quick sanity print.
        in_window = {d for d in dates if FULL_START - timedelta(days=10) <= d <= FULL_END + timedelta(days=10)}
        events[name] = dates
        print(f"  {name}: {len(dates)} total dates loaded, {len(in_window)} fall within (padded) 2020-2024")
    return events


def min_days_to_any_event(d: date, all_event_dates: set) -> int:
    """Minimum absolute calendar-day distance from d to the nearest event date
    (0 = the event date itself)."""
    if d in all_event_dates:
        return 0
    # Search outward; events are sparse enough this is fast for a small window.
    for delta in range(1, 15):
        if (d - timedelta(days=delta)) in all_event_dates or (d + timedelta(days=delta)) in all_event_dates:
            return delta
    return 15  # capped -- "far from any event"


def characterize(qualifying: pd.DataFrame, outcome_col: str, sign_col: str, label: str, all_event_dates: set,
                  pre_aligned: bool = False):
    df = qualifying.copy()
    if pre_aligned:
        # outcome_col is ALREADY a correctly-oriented (positive=win) P&L column --
        # do not multiply by sign_col again (used for H_XXXXX, whose own native
        # `aligned_move` convention is inverted; the caller already flipped it).
        df["aligned_move"] = df[outcome_col]
    else:
        df["aligned_move"] = np.sign(df[sign_col]) * df[outcome_col]
    df["days_to_event"] = df["date"].apply(lambda d: min_days_to_any_event(d, all_event_dates))

    print(f"\n{'='*95}\n{label} -- reliability by proximity to nearest FOMC/CPI/NFP date\n{'='*95}")
    print(f"n = {len(df)}")
    buckets = [(0, 0, "ON the event day itself"),
               (1, 1, "1 day from an event"),
               (2, 3, "2-3 days from an event"),
               (4, 7, "4-7 days from an event"),
               (8, 15, "8+ days from any event (far)")]
    for lo, hi, name in buckets:
        sub = df[(df["days_to_event"] >= lo) & (df["days_to_event"] <= hi)]
        if len(sub) == 0:
            print(f"  {name:>28}: n=0")
            continue
        win_rate = (sub["aligned_move"] > 0).mean() * 100
        print(f"  {name:>28}: n={len(sub):>4}  mean={sub['aligned_move'].mean():+8.2f}pt  win%={win_rate:5.1f}%")

    # A single clean split: "near" (<=1 day) vs "far" (>=2 days), the natural,
    # simplest binary distinction, not a fitted threshold.
    near = df[df["days_to_event"] <= 1]
    far = df[df["days_to_event"] >= 2]
    print(f"\n  Simple near(<=1d)/far(>=2d) split:")
    print(f"    near an event (n={len(near)}): mean={near['aligned_move'].mean():+.2f}pt  "
          f"win%={(near['aligned_move'] > 0).mean() * 100:.1f}%")
    print(f"    far from an event (n={len(far)}): mean={far['aligned_move'].mean():+.2f}pt  "
          f"win%={(far['aligned_move'] > 0).mean() * 100:.1f}%")

    # How many of the worst 20 days (already inspected manually in Part 4 for ZZZZZ)
    # actually fall near an event date? A direct, quantitative check of that
    # visual observation.
    worst20 = df.nsmallest(20, "aligned_move")
    near_frac = (worst20["days_to_event"] <= 1).mean() * 100
    print(f"\n  Of the worst 20 individual days, {near_frac:.0f}% fall within 1 day of a scheduled "
          f"FOMC/CPI/NFP event (vs a base rate of {(df['days_to_event'] <= 1).mean() * 100:.1f}% "
          f"of ALL qualifying days).")


def main():
    print("Loading FOMC/CPI/NFP event calendars (already-owned, no new data)...")
    events = load_event_dates()
    all_event_dates = set().union(*events.values())
    print(f"  Combined unique event dates (any of the 3 types): {len(all_event_dates)}")

    print("\nLoading MNQ full 2020-2024 RTH bars...")
    rth = build_rth_bars(FULL_START, FULL_END)

    # BUG CAUGHT AND FIXED before trusting any result (RESEARCH_RULES.md 0.7 -- new
    # characterization code may and must be corrected before its output is
    # trusted, since no frozen hypothesis result has been seen): the first
    # draft ran this analysis on the FULL merged panel (n=1269, both low- AND
    # high-relative-volume days), not on H_ZZZZZ's own actual qualifying
    # subset (the low-volume-filtered days the hypothesis itself fires on).
    # Fixed to reproduce Part 4's/Part 5's own exact convention: freeze the
    # volume_ratio threshold from the DEV block only, then filter before use.
    zzzzz_dev = build_combined_panel(FULL_START, DEV_END, FULL_START - timedelta(days=10), DEV_END)
    frozen_threshold = zzzzz_dev["volume_ratio"].median()
    zzzzz_all = build_combined_panel(FULL_START, FULL_END, FULL_START - timedelta(days=10), FULL_END)
    zzzzz = zzzzz_all[zzzzz_all["volume_ratio"] < frozen_threshold].copy()
    print(f"Frozen (dev-derived) volume_ratio threshold: {frozen_threshold:.4f}")
    print(f"H_ZZZZZ's own actual qualifying subset (low-volume-filtered): n={len(zzzzz)} "
          f"(out of {len(zzzzz_all)} total days with a valid predictor)")
    characterize(zzzzz, "rest_move", "total_early_move", "H_ZZZZZ", all_event_dates)

    # XXXXX (the genuinely independent alternative) checked too, per the owner's
    # own instruction to keep it as a parallel track, not discard it.
    daily_moves = build_daily_moves(rth)
    streak_panel = build_streak_panel(daily_moves)
    xxxxx = streak_panel[streak_panel["prior_streak_len"] >= STREAK_THRESHOLD].copy()
    xxxxx["trade_pnl"] = -xxxxx["aligned_move"]  # correct polarity (XXXXX's native convention is inverted)
    characterize(xxxxx, "trade_pnl", None, "H_XXXXX", all_event_dates, pre_aligned=True)


if __name__ == "__main__":
    main()
