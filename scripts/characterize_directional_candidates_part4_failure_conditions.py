"""Budget-free characterization (RESEARCH_RULES.md 0.14/0.20) -- Part 4: failure
conditions for the strongest candidate, H_ZZZZZ (and its close relative
H_UUUUU for comparison). When does the signal fail? Checks two natural,
pre-specified questions (not a threshold search): does the PREDICTOR's
own magnitude relate to reliability, and does failure cluster by day-of-
week or VIX-implied volatility regime. NOT a new hypothesis test, NOT
logged against the (fully exhausted) MNQ variant budget, NOT a threshold
optimization -- purely descriptive, no new decision rule is proposed.
"""
from __future__ import annotations

import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_zzzzz_total_early_move_low_volume_mnq import build_combined_panel as build_zzzzz_panel
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH

FULL_START = date(2020, 1, 1)
FULL_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)


def main():
    zzzzz_dev = build_zzzzz_panel(FULL_START, DEV_END, FULL_START - timedelta(days=10), DEV_END)
    frozen_threshold = zzzzz_dev["volume_ratio"].median()
    zzzzz_full = build_zzzzz_panel(FULL_START, FULL_END, FULL_START - timedelta(days=10), FULL_END)
    low = zzzzz_full[zzzzz_full["volume_ratio"] < frozen_threshold].copy()
    low["aligned_move"] = np.sign(low["total_early_move"]) * low["rest_move"]
    low["abs_predictor"] = low["total_early_move"].abs()
    print(f"n = {len(low)} (H_ZZZZZ's own qualifying subset, full 2020-2024 sample)")

    print(f"\n{'='*90}\n1. Does the PREDICTOR's own magnitude relate to outcome reliability?\n{'='*90}")
    print("(A pre-specified, natural question -- NOT a threshold search for a better cutoff)")
    r_mag, p_mag = stats.pearsonr(low["abs_predictor"], low["aligned_move"])
    print(f"  Correlation(|total_early_move|, aligned_move) = {r_mag:+.4f}  p={p_mag:.4g}")
    terciles = pd.qcut(low["abs_predictor"], 3, labels=["small signal", "medium signal", "large signal"])
    for label in ["small signal", "medium signal", "large signal"]:
        sub = low[terciles == label]
        print(f"  {label:>14} (n={len(sub)}): mean aligned_move={sub['aligned_move'].mean():+.3f}pt  "
              f"win%={100*(sub['aligned_move']>0).mean():.1f}%")

    print(f"\n{'='*90}\n2. Does failure cluster by day-of-week?\n{'='*90}")
    low["dow"] = pd.to_datetime(low["date"]).dt.day_name()
    for dow in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]:
        sub = low[low["dow"] == dow]
        if len(sub) < 10:
            continue
        print(f"  {dow:>10} (n={len(sub)}): mean aligned_move={sub['aligned_move'].mean():+.3f}pt  "
              f"win%={100*(sub['aligned_move']>0).mean():.1f}%")

    print(f"\n{'='*90}\n3. Does the signal's own reliability vary with broad-market VIX level (a pre-existing, already-owned series)?\n{'='*90}")
    try:
        vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
        vix = vix.dropna(subset=["VIXCLS"])
        low["date_ts"] = pd.to_datetime(low["date"])
        low_vix = low.merge(vix.rename(columns={"observation_date": "date_ts"}), on="date_ts", how="left")
        low_vix = low_vix.dropna(subset=["VIXCLS"])
        print(f"  n = {len(low_vix)} days with a matched same-day VIX close")
        vix_terciles = pd.qcut(low_vix["VIXCLS"], 3, labels=["low VIX", "medium VIX", "high VIX"])
        for label in ["low VIX", "medium VIX", "high VIX"]:
            sub = low_vix[vix_terciles == label]
            print(f"  {label:>10} (n={len(sub)}): mean aligned_move={sub['aligned_move'].mean():+.3f}pt  "
                  f"win%={100*(sub['aligned_move']>0).mean():.1f}%")
    except Exception as e:
        print(f"  Could not merge VIX (non-fatal, skipping): {e}")

    print(f"\n{'='*90}\n4. The worst 20 individual days -- any obvious shared pattern?\n{'='*90}")
    worst = low.sort_values("aligned_move").head(20)[["date", "total_early_move", "rest_move", "aligned_move"]]
    print(worst.to_string(index=False))


if __name__ == "__main__":
    main()
