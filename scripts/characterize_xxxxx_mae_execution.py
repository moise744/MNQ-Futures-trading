"""Budget-free characterization (RESEARCH_RULES.md 0.14/0.20) -- MAE and finer time
structure for H_XXXXX (streak-length-exhaustion reversal), mirroring the
same execution-design characterization already done for H_ZZZZZ
(characterize_directional_candidates_part5_...py) so that any future
formal execution-layer trial on XXXXX (per the owner's own explicit
instruction to keep XXXXX as the independent alternative and give it the
same rigor) is informed by real MAE data, not a guessed stop distance.
NOT a new hypothesis test, NOT logged against the MNQ variant budget, does
NOT modify H_XXXXX's own frozen construction.
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.streak_length_reversal_evidence_gathering import build_daily_moves, build_streak_panel

FULL_START = date(2020, 1, 1)
FULL_END = date(2024, 12, 31)
STREAK_THRESHOLD = 3
WINDOW_START = time(9, 30)
WINDOW_END = time(16, 0)


def minute_path(rth: pd.DataFrame, qualifying: pd.DataFrame) -> pd.DataFrame:
    """For each qualifying (streak-exhaustion) day, build the full 1-minute
    aligned path (reversal-trade P&L, sign-adjusted) from the 09:30 open
    through the full RTH session."""
    sign_map = dict(zip(qualifying["date"], -qualifying["prior_streak_sign"]))  # reversal direction
    rows = []
    for d, sign in sign_map.items():
        day_bars = rth[rth["trading_date"] == d].sort_values("ny_time")
        window_bars = day_bars[(day_bars["ny_time"] >= WINDOW_START) & (day_bars["ny_time"] <= WINDOW_END)]
        if len(window_bars) < 5:
            continue
        window_open = window_bars["open"].iloc[0]
        open_dt = pd.Timestamp.combine(pd.Timestamp(d), WINDOW_START)
        for _, bar in window_bars.iterrows():
            bar_dt = pd.Timestamp.combine(pd.Timestamp(d), bar["ny_time"])
            minutes = (bar_dt - open_dt).total_seconds() / 60.0
            aligned = sign * (bar["close"] - window_open)
            rows.append({"date": d, "minutes_since_open": minutes, "aligned_move": aligned})
    return pd.DataFrame(rows)


def summarize_mae(path_df: pd.DataFrame) -> None:
    per_day = []
    for d, grp in path_df.groupby("date"):
        grp = grp.sort_values("minutes_since_open")
        running_min = grp["aligned_move"].cummin()
        mae = running_min.min()
        final = grp["aligned_move"].iloc[-1]
        per_day.append({"date": d, "mae": mae, "final": final})
    mae_df = pd.DataFrame(per_day)
    n = len(mae_df)
    print(f"  n = {n} days with full 1-minute path data")
    print(f"  Mean MAE:   {mae_df['mae'].mean():+.2f}pt")
    print(f"  Median MAE: {mae_df['mae'].median():+.2f}pt")
    print(f"  10th pct MAE: {mae_df['mae'].quantile(0.10):+.2f}pt")
    print(f"  25th pct MAE: {mae_df['mae'].quantile(0.25):+.2f}pt")
    print(f"  Mean final aligned outcome: {mae_df['final'].mean():+.2f}pt")
    print(f"\n  Hypothetical fixed-stop survivability (descriptive only, no stop is being proposed):")
    for stop_dist in [5, 10, 15, 20, 25, 30, 40, 50, 75, 100]:
        stopped = (mae_df["mae"] <= -stop_dist).mean() * 100
        survived = mae_df[mae_df["mae"] > -stop_dist]
        surv_mean = survived["final"].mean() if len(survived) > 0 else float("nan")
        print(f"    stop={stop_dist:>4}pt: {stopped:5.1f}% of days would be stopped out; "
              f"survivors' own mean final outcome = {surv_mean:+.2f}pt (n={len(survived)})")


def main():
    print("Loading MNQ full 2020-2024 RTH bars (1-minute resolution)...")
    rth = build_rth_bars(FULL_START, FULL_END)

    daily_moves = build_daily_moves(rth)
    streak_panel = build_streak_panel(daily_moves)
    xxxxx = streak_panel[streak_panel["prior_streak_len"] >= STREAK_THRESHOLD].copy()
    print(f"H_XXXXX's own qualifying subset (streak >= {STREAK_THRESHOLD}): n={len(xxxxx)}")

    print(f"\n{'='*95}\nA. Finer (1-minute) time structure -- H_XXXXX full qualifying sample\n{'='*95}")
    path = minute_path(rth, xxxxx)
    checkpoints_min = [15, 30, 45, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330, 360, 390]
    for cp in checkpoints_min:
        window = path[path["minutes_since_open"] <= cp]
        by_day_last = window.sort_values("minutes_since_open").groupby("date")["aligned_move"].last()
        print(f"  by +{cp:>3} min: mean aligned move = {by_day_last.mean():+.3f}pt  (n={by_day_last.count()})")

    print(f"\n{'='*95}\nB. Max Adverse Excursion (MAE) -- H_XXXXX full qualifying sample\n{'='*95}")
    summarize_mae(path)


if __name__ == "__main__":
    main()
