"""Budget-free characterization (RESEARCH_RULES.md 0.14/0.20) -- Part 3: WHEN does
the predicted continuation/reversal actually happen for the 4 established
MNQ directional candidates? Checkpoints the average cumulative aligned
move at several points through the relevant session, for each candidate's
own already-qualifying subset. NOT a new hypothesis test, NOT logged
against the (fully exhausted) MNQ variant budget.
"""
from __future__ import annotations

import sys
from datetime import date, time, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.opening_volume_confirmed_direction_evidence_gathering import build_panel as build_uuuuu_raw_panel
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_ttttt_rolling_baseline_joint_model import ROLLING_WINDOW, causal_rolling_ratio
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date
from scripts.phase5_hypothesis_zzzzz_total_early_move_low_volume_mnq import build_combined_panel as build_zzzzz_panel
from scripts.streak_length_reversal_evidence_gathering import build_daily_moves, build_streak_panel
from scripts.total_early_move_continuation_evidence_gathering import (
    build_mnq_daily_panel,
    build_overnight_gaps,
    build_panel as build_yyyyy_panel,
)

FULL_START = date(2020, 1, 1)
FULL_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)
STREAK_THRESHOLD = 3

# Checkpoints within the 10:00-16:00 "rest of day" window for UUUUU/YYYYY/ZZZZZ.
REST_CHECKPOINTS = [time(10, 30), time(11, 0), time(11, 30), time(12, 30), time(13, 30),
                    time(14, 30), time(15, 30), time(16, 0)]
# Checkpoints within the full 09:30-16:00 RTH window for XXXXX (the day AFTER the streak).
FULL_DAY_CHECKPOINTS = [time(9, 45), time(10, 0), time(10, 30), time(11, 0), time(12, 0),
                        time(13, 0), time(14, 0), time(15, 0), time(16, 0)]


def cumulative_path(rth: pd.DataFrame, qualifying_dates: set, sign_map: dict, window_start: time,
                     checkpoints: list, window_open_col: str = None) -> pd.DataFrame:
    """For each qualifying day, compute the aligned (sign-adjusted) cumulative move from window_start's
    own open price to each checkpoint's own most-recent close. Returns one row per checkpoint with the
    MEAN aligned cumulative move across all qualifying days."""
    rows_per_day = []
    for d in qualifying_dates:
        day_bars = rth[rth["trading_date"] == d].sort_values("ny_time")
        window_bars = day_bars[day_bars["ny_time"] >= window_start]
        if len(window_bars) < 5:
            continue
        window_open = window_bars["open"].iloc[0]
        sign = sign_map[d]
        row = {"date": d}
        for cp in checkpoints:
            cp_bars = window_bars[window_bars["ny_time"] <= cp]
            if len(cp_bars) == 0:
                row[str(cp)] = np.nan
                continue
            row[str(cp)] = sign * (cp_bars["close"].iloc[-1] - window_open)
        rows_per_day.append(row)
    per_day = pd.DataFrame(rows_per_day)
    means = per_day[[str(cp) for cp in checkpoints]].mean()
    return means, len(per_day)


def main():
    print("Loading MNQ full 2020-2024 RTH bars...")
    rth = build_rth_bars(FULL_START, FULL_END)
    rth_dev = build_rth_bars(FULL_START, DEV_END)

    print(f"\n{'='*90}\nH_UUUUU -- cumulative aligned move from 10:00 open through the rest of the day\n{'='*90}")
    uuuuu_dev = build_uuuuu_raw_panel(rth_dev)
    uuuuu_dev["volume_ratio"] = causal_rolling_ratio(uuuuu_dev["opening_volume"], ROLLING_WINDOW)
    frozen_uuuuu_threshold = uuuuu_dev.dropna(subset=["volume_ratio"])["volume_ratio"].median()
    uuuuu_full = build_uuuuu_raw_panel(rth)
    uuuuu_full["volume_ratio"] = causal_rolling_ratio(uuuuu_full["opening_volume"], ROLLING_WINDOW)
    uuuuu_full = uuuuu_full.dropna(subset=["volume_ratio"])
    uuuuu_low = uuuuu_full[uuuuu_full["volume_ratio"] < frozen_uuuuu_threshold]
    uuuuu_dates = set(uuuuu_low["date"])
    uuuuu_sign = dict(zip(uuuuu_low["date"], np.sign(uuuuu_low["opening_move"])))
    means_u, n_u = cumulative_path(rth, uuuuu_dates, uuuuu_sign, time(10, 0), REST_CHECKPOINTS)
    print(f"n = {n_u}")
    for cp, val in means_u.items():
        print(f"  by {cp}: mean aligned cumulative move = {val:+.3f}pt")

    print(f"\n{'='*90}\nH_ZZZZZ -- cumulative aligned move from 10:00 open through the rest of the day\n{'='*90}")
    zzzzz_dev = build_zzzzz_panel(FULL_START, DEV_END, FULL_START - timedelta(days=10), DEV_END)
    frozen_zzzzz_threshold = zzzzz_dev["volume_ratio"].median()
    zzzzz_full = build_zzzzz_panel(FULL_START, FULL_END, FULL_START - timedelta(days=10), FULL_END)
    zzzzz_low = zzzzz_full[zzzzz_full["volume_ratio"] < frozen_zzzzz_threshold]
    zzzzz_dates = set(zzzzz_low["date"])
    zzzzz_sign = dict(zip(zzzzz_low["date"], np.sign(zzzzz_low["total_early_move"])))
    means_z, n_z = cumulative_path(rth, zzzzz_dates, zzzzz_sign, time(10, 0), REST_CHECKPOINTS)
    print(f"n = {n_z}")
    for cp, val in means_z.items():
        print(f"  by {cp}: mean aligned cumulative move = {val:+.3f}pt")

    print(f"\n{'='*90}\nH_YYYYY -- cumulative aligned move from 10:00 open through the rest of the day (full sample)\n{'='*90}")
    daily_yyyyy = build_mnq_daily_panel(rth)
    full_minute = load_continuous_front_month(start=FULL_START - timedelta(days=10), end=FULL_END)
    full_minute = build_corrected_trading_date(full_minute)
    gaps = build_overnight_gaps(full_minute, daily_yyyyy)
    yyyyy_panel = build_yyyyy_panel(daily_yyyyy, gaps)
    yyyyy_dates = set(yyyyy_panel["date"])
    yyyyy_sign = dict(zip(yyyyy_panel["date"], np.sign(yyyyy_panel["total_early_move"])))
    means_y, n_y = cumulative_path(rth, yyyyy_dates, yyyyy_sign, time(10, 0), REST_CHECKPOINTS)
    print(f"n = {n_y}")
    for cp, val in means_y.items():
        print(f"  by {cp}: mean aligned cumulative move = {val:+.3f}pt")

    print(f"\n{'='*90}\nH_XXXXX -- cumulative aligned (reversal-trade) move across the FULL next RTH day\n{'='*90}")
    daily_moves = build_daily_moves(rth)
    streak_panel = build_streak_panel(daily_moves)
    xxxxx_long = streak_panel[streak_panel["prior_streak_len"] >= STREAK_THRESHOLD]
    xxxxx_dates = set(xxxxx_long["date"])
    # trade P&L sign = -1 * prior_streak_sign (betting against the streak)
    xxxxx_sign = dict(zip(xxxxx_long["date"], -xxxxx_long["prior_streak_sign"]))
    means_x, n_x = cumulative_path(rth, xxxxx_dates, xxxxx_sign, time(9, 30), FULL_DAY_CHECKPOINTS)
    print(f"n = {n_x}")
    for cp, val in means_x.items():
        print(f"  by {cp}: mean aligned cumulative move = {val:+.3f}pt")


if __name__ == "__main__":
    main()
