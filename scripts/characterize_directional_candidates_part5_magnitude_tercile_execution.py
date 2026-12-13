"""Budget-free characterization (RESEARCH_RULES.md 0.14/0.20) -- Part 5: for H_ZZZZZ's
OWN already-identified top-magnitude tercile (the pre-specified, already-computed
|total_early_move| split from Part 4 -- NOT a new threshold search), characterize
what a genuine intraday EXECUTION design would need to know:

  (a) finer-grained (1-minute) time structure specifically within this subset --
      does the edge front-load faster than the full ZZZZZ sample, making a
      genuine scalp-length hold plausible?
  (b) Maximum Adverse Excursion (MAE) -- before the eventual favorable resolution,
      how far against the signal does price typically travel? This is the raw
      material a stop-loss design needs, not a stop design itself.

This does NOT modify H_ZZZZZ's own frozen construction, does NOT test a new
hypothesis, and does NOT propose or fit a specific stop/target/entry rule --
it only describes the already-computed, already-qualifying subset's own
intraday path so a FUTURE formal hypothesis (once budget-authorized) can be
pre-registered with a well-motivated, non-arbitrary execution design instead
of a guessed one. NOT logged against the (fully exhausted) MNQ variant budget.
"""
from __future__ import annotations

import sys
from datetime import date, time, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_zzzzz_total_early_move_low_volume_mnq import build_combined_panel

FULL_START = date(2020, 1, 1)
FULL_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)
WINDOW_START = time(10, 0)
WINDOW_END = time(16, 0)


def minute_path(rth: pd.DataFrame, qualifying: pd.DataFrame) -> pd.DataFrame:
    """For each qualifying day, build the full 1-minute aligned path (sign-adjusted
    cumulative move from the 10:00 open) through the rest of the session. Returns a
    long DataFrame: date, minutes_since_open, aligned_move."""
    sign_map = dict(zip(qualifying["date"], np.sign(qualifying["total_early_move"])))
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
    """For each day, compute the running minimum (worst adverse excursion) of the
    aligned path up to the point of the eventual close-of-day outcome, and the mean
    final outcome, so a stop-loss's own natural distance can be read off directly."""
    per_day = []
    for d, grp in path_df.groupby("date"):
        grp = grp.sort_values("minutes_since_open")
        running_min = grp["aligned_move"].cummin()
        mae = running_min.min()  # worst point reached all day (negative = adverse)
        final = grp["aligned_move"].iloc[-1]
        per_day.append({"date": d, "mae": mae, "final": final})
    mae_df = pd.DataFrame(per_day)
    n = len(mae_df)
    print(f"  n = {n} days with full 1-minute path data")
    print(f"  Mean MAE (worst intraday adverse point, aligned):  {mae_df['mae'].mean():+.2f}pt")
    print(f"  Median MAE:                                        {mae_df['mae'].median():+.2f}pt")
    print(f"  10th pct MAE (worst 10% of days):                  {mae_df['mae'].quantile(0.10):+.2f}pt")
    print(f"  25th pct MAE:                                       {mae_df['mae'].quantile(0.25):+.2f}pt")
    print(f"  Mean final aligned outcome:                        {mae_df['final'].mean():+.2f}pt")
    # For a range of hypothetical fixed stop distances, what fraction of days would
    # have been stopped out before their own eventual resolution?
    print(f"\n  Hypothetical fixed-stop survivability (descriptive only, no stop is being proposed):")
    for stop_dist in [10, 15, 20, 25, 30, 40, 50, 75, 100]:
        stopped = (mae_df["mae"] <= -stop_dist).mean() * 100
        # of the days that were NOT stopped, what's their mean final outcome?
        survived = mae_df[mae_df["mae"] > -stop_dist]
        surv_mean = survived["final"].mean() if len(survived) > 0 else float("nan")
        print(f"    stop={stop_dist:>4}pt: {stopped:5.1f}% of days would be stopped out; "
              f"survivors' own mean final outcome = {surv_mean:+.2f}pt (n={len(survived)})")


def main():
    print("Loading MNQ full 2020-2024 RTH bars (1-minute resolution)...")
    rth = build_rth_bars(FULL_START, FULL_END)

    # BUG CAUGHT AND FIXED before trusting any result (RESEARCH_RULES.md 0.7 -- new
    # characterization code, not a frozen hypothesis, may and must be corrected
    # before its output is trusted): the first draft of this script ran the
    # magnitude-tercile/MAE analysis on the FULL merged panel (n=1269, both
    # low- AND high-relative-volume days), not on H_ZZZZZ's own actual
    # qualifying subset (the low-volume-filtered days the hypothesis itself
    # fires on). Fixed to reproduce Part 4's own exact convention: freeze the
    # volume_ratio threshold from the DEV block only, then filter the full
    # sample to volume_ratio < threshold before anything else.
    dev = build_combined_panel(FULL_START, DEV_END, FULL_START - timedelta(days=10), DEV_END)
    frozen_threshold = dev["volume_ratio"].median()
    all_days = build_combined_panel(FULL_START, FULL_END, FULL_START - timedelta(days=10), FULL_END)
    full = all_days[all_days["volume_ratio"] < frozen_threshold].copy()
    print(f"Frozen (dev-derived) volume_ratio threshold: {frozen_threshold:.4f}")
    print(f"H_ZZZZZ's own actual qualifying subset (low-volume-filtered): n={len(full)} "
          f"(out of {len(all_days)} total days with a valid predictor)")
    magnitude = full["total_early_move"].abs()
    tercile_edges = magnitude.quantile([1 / 3, 2 / 3]).values
    top = full[magnitude >= tercile_edges[1]].copy()
    bottom = full[magnitude < tercile_edges[0]].copy()
    print(f"Full ZZZZZ qualifying sample: n={len(full)}")
    print(f"Top-magnitude tercile (already identified in Part 4): n={len(top)}, "
          f"threshold |total_early_move| >= {tercile_edges[1]:.2f}pt")
    print(f"Bottom-magnitude tercile (already identified as showing NO edge): n={len(bottom)}")

    print(f"\n{'='*95}\nA. Finer (1-minute) time structure -- TOP-MAGNITUDE TERCILE only\n{'='*95}")
    path_top = minute_path(rth, top)
    checkpoints_min = [15, 30, 45, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330, 360]
    for cp in checkpoints_min:
        window = path_top[path_top["minutes_since_open"] <= cp]
        by_day_last = window.sort_values("minutes_since_open").groupby("date")["aligned_move"].last()
        n_days_reached = by_day_last.count()
        print(f"  by +{cp:>3} min: mean aligned move = {by_day_last.mean():+.3f}pt  (n={n_days_reached})")

    print(f"\n{'='*95}\nB. For comparison -- BOTTOM-MAGNITUDE TERCILE (already known: no edge)\n{'='*95}")
    path_bot = minute_path(rth, bottom)
    for cp in checkpoints_min:
        window = path_bot[path_bot["minutes_since_open"] <= cp]
        by_day_last = window.sort_values("minutes_since_open").groupby("date")["aligned_move"].last()
        print(f"  by +{cp:>3} min: mean aligned move = {by_day_last.mean():+.3f}pt  (n={by_day_last.count()})")

    print(f"\n{'='*95}\nC. Max Adverse Excursion (MAE) -- TOP-MAGNITUDE TERCILE\n{'='*95}")
    summarize_mae(path_top)

    print(f"\n{'='*95}\nD. Max Adverse Excursion (MAE) -- FULL ZZZZZ qualifying sample (for contrast)\n{'='*95}")
    path_full = minute_path(rth, full)
    summarize_mae(path_full)


if __name__ == "__main__":
    main()
