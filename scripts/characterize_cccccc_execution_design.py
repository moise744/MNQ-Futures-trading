"""Budget-free characterization (RESEARCH_RULES.md 0.14/0.20) -- H_CCCCCC's own
execution-design requirements: finer time structure beyond the already-
validated 30-minute horizon, Max Adverse Excursion (MAE) from the touch
price, and a realistic-cost-tier viability check. NOT a new hypothesis
test, NOT logged against the MNQ variant budget, does NOT modify
H_CCCCCC's own frozen (already-SUPPORTED) 30-minute raw-edge construction
-- mirrors the same characterization already done for H_ZZZZZ before its
own execution-layer trial (H_AAAAAA).
"""
from __future__ import annotations

import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.prior_day_high_low_reversion_evidence_gathering import build_daily_levels, find_first_touches

FULL_START = date(2020, 1, 1)
FULL_END = date(2024, 12, 31)
COST_TIERS = {"LOW (0.5pt RT)": 0.5, "MEDIUM (1.0pt RT)": 1.0, "HIGH (2.0pt RT)": 2.0}


def build_extended_path(rth: pd.DataFrame, touches: pd.DataFrame) -> pd.DataFrame:
    """For each touch event, build the full 1-minute path of the CONTINUATION
    trade's own aligned P&L (long from a resistance touch, short from a
    support touch) from the touch bar through the RTH close."""
    rows = []
    for _, touch in touches.iterrows():
        d = touch["date"]
        day_bars = rth[rth["trading_date"] == d].sort_values("ny_time").reset_index(drop=True)
        touch_bar = int(touch["touch_bar"])
        if touch_bar >= len(day_bars):
            continue
        touch_price = touch["touch_price"]
        # Continuation direction: LONG for a resistance touch, SHORT for a support touch.
        direction = 1.0 if touch["level_type"] == "resistance" else -1.0
        remaining = day_bars.iloc[touch_bar:].reset_index(drop=True)
        for i, bar in remaining.iterrows():
            aligned = direction * (bar["close"] - touch_price)
            rows.append({"date": d, "level_type": touch["level_type"], "minutes_since_touch": i,
                         "aligned_move": aligned, "bar_high": bar["high"], "bar_low": bar["low"],
                         "direction": direction, "touch_price": touch_price})
    return pd.DataFrame(rows)


def summarize_time_structure(path_df: pd.DataFrame, checkpoints: list) -> None:
    for cp in checkpoints:
        window = path_df[path_df["minutes_since_touch"] <= cp]
        by_event = window.sort_values("minutes_since_touch").groupby("date")["aligned_move"].last()
        print(f"  by +{cp:>3} min: mean aligned move = {by_event.mean():+.3f}pt  (n={by_event.count()})")


def summarize_mae(path_df: pd.DataFrame, outer_minutes: int) -> pd.DataFrame:
    per_event = []
    for d, grp in path_df[path_df["minutes_since_touch"] <= outer_minutes].groupby("date"):
        grp = grp.sort_values("minutes_since_touch")
        running_min = grp["aligned_move"].cummin()
        mae = running_min.min()
        final = grp["aligned_move"].iloc[-1]
        per_event.append({"date": d, "mae": mae, "final": final})
    mae_df = pd.DataFrame(per_event)
    n = len(mae_df)
    print(f"  n = {n} events with full path data (within +{outer_minutes} min)")
    print(f"  Mean MAE:   {mae_df['mae'].mean():+.2f}pt")
    print(f"  Median MAE: {mae_df['mae'].median():+.2f}pt")
    print(f"  10th pct MAE: {mae_df['mae'].quantile(0.10):+.2f}pt")
    print(f"  25th pct MAE: {mae_df['mae'].quantile(0.25):+.2f}pt")
    print(f"  Mean final (at +{outer_minutes}min): {mae_df['final'].mean():+.2f}pt")
    print(f"\n  Hypothetical fixed-stop survivability (descriptive only, no stop is being proposed):")
    for stop_dist in [3, 5, 10, 15, 20, 25, 30, 40, 50]:
        stopped = (mae_df["mae"] <= -stop_dist).mean() * 100
        survived = mae_df[mae_df["mae"] > -stop_dist]
        surv_mean = survived["final"].mean() if len(survived) > 0 else float("nan")
        print(f"    stop={stop_dist:>4}pt: {stopped:5.1f}% of events would be stopped out; "
              f"survivors' own mean final outcome = {surv_mean:+.2f}pt (n={len(survived)})")
    return mae_df


def cost_viability(path_df: pd.DataFrame, checkpoints: list) -> None:
    print(f"\n  Net-of-cost mean outcome at each horizon (raw gross mean minus each cost tier's round-trip):")
    for cp in checkpoints:
        window = path_df[path_df["minutes_since_touch"] <= cp]
        by_event = window.sort_values("minutes_since_touch").groupby("date")["aligned_move"].last()
        gross = by_event.mean()
        line = f"  +{cp:>3}min: gross={gross:+7.2f}pt  "
        for tier_name, cost in COST_TIERS.items():
            net = gross - cost
            line += f"| {tier_name.split()[0]}: net={net:+7.2f}pt  "
        print(line)


def main():
    print("Loading MNQ full 2020-2024 RTH bars (1-minute resolution)...")
    rth = build_rth_bars(FULL_START, FULL_END)
    daily = build_daily_levels(rth)
    touches = find_first_touches(rth, daily)
    print(f"H_CCCCCC's own qualifying touch events (full 2020-2024 sample): n={len(touches)} "
          f"({(touches['level_type']=='resistance').sum()} resistance, "
          f"{(touches['level_type']=='support').sum()} support)")

    print("\nBuilding extended 1-minute continuation paths from each touch...")
    path = build_extended_path(rth, touches)

    print(f"\n{'='*95}\nA. Finer time structure beyond the already-validated 30-minute horizon\n{'='*95}")
    checkpoints_min = [5, 10, 15, 20, 25, 30, 45, 60, 90, 120, 180, 240, 300, 360]
    summarize_time_structure(path, checkpoints_min)

    print(f"\n{'='*95}\nB. By level type (resistance-long vs. support-short)\n{'='*95}")
    for lt in ["resistance", "support"]:
        print(f"\n  -- {lt} --")
        summarize_time_structure(path[path["level_type"] == lt], [15, 30, 60, 120, 240, 360])

    print(f"\n{'='*95}\nC. Max Adverse Excursion (MAE) from the touch price, within +60 minutes\n{'='*95}")
    summarize_mae(path, 60)

    print(f"\n{'='*95}\nD. Max Adverse Excursion (MAE) from the touch price, within +30 minutes (the validated horizon)\n{'='*95}")
    summarize_mae(path, 30)

    print(f"\n{'='*95}\nE. Realistic cost-tier viability (RESEARCH_RULES.md 0.4)\n{'='*95}")
    cost_viability(path, checkpoints_min)


if __name__ == "__main__":
    main()
