"""Budget-free characterization (RESEARCH_RULES.md 0.14/0.20) -- Part 2: overlap
between the 4 established MNQ directional candidates. Are H_UUUUU,
H_XXXXX, H_YYYYY, and H_ZZZZZ genuinely different information, or are
they mostly detecting the same underlying phenomenon? NOT a new
hypothesis test, NOT logged against the (fully exhausted) MNQ variant
budget. Uses the full 2020-2024 sample for descriptive purposes.
"""
from __future__ import annotations

import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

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


def main():
    print("Loading MNQ full 2020-2024 RTH bars...")
    rth = build_rth_bars(FULL_START, FULL_END)
    rth_dev = build_rth_bars(FULL_START, DEV_END)

    # Build each candidate's own FULL (unfiltered) panel with its own predictor and its own qualifying mask.
    uuuuu_dev = build_uuuuu_raw_panel(rth_dev)
    uuuuu_dev["volume_ratio"] = causal_rolling_ratio(uuuuu_dev["opening_volume"], ROLLING_WINDOW)
    frozen_uuuuu_threshold = uuuuu_dev.dropna(subset=["volume_ratio"])["volume_ratio"].median()
    uuuuu_full = build_uuuuu_raw_panel(rth)
    uuuuu_full["volume_ratio"] = causal_rolling_ratio(uuuuu_full["opening_volume"], ROLLING_WINDOW)
    uuuuu_full = uuuuu_full.dropna(subset=["volume_ratio"])
    uuuuu_full["uuuuu_qualifies"] = uuuuu_full["volume_ratio"] < frozen_uuuuu_threshold

    daily_yyyyy = build_mnq_daily_panel(rth)
    full_minute = load_continuous_front_month(start=FULL_START - timedelta(days=10), end=FULL_END)
    full_minute = build_corrected_trading_date(full_minute)
    gaps = build_overnight_gaps(full_minute, daily_yyyyy)
    yyyyy_panel = build_yyyyy_panel(daily_yyyyy, gaps)
    yyyyy_panel["yyyyy_qualifies"] = True  # unconditioned, every day "qualifies"

    zzzzz_dev = build_zzzzz_panel(FULL_START, DEV_END, FULL_START - timedelta(days=10), DEV_END)
    frozen_zzzzz_threshold = zzzzz_dev["volume_ratio"].median()
    zzzzz_full = build_zzzzz_panel(FULL_START, FULL_END, FULL_START - timedelta(days=10), FULL_END)
    zzzzz_full["zzzzz_qualifies"] = zzzzz_full["volume_ratio"] < frozen_zzzzz_threshold

    daily_moves = build_daily_moves(rth)
    streak_panel = build_streak_panel(daily_moves)
    streak_panel["xxxxx_qualifies"] = streak_panel["prior_streak_len"] >= STREAK_THRESHOLD

    print(f"\n{'='*90}\n1. DEFINITIONAL RELATIONSHIP CHECK -- is ZZZZZ literally a subset/combination of UUUUU and YYYYY?\n{'='*90}")
    merged_uz = uuuuu_full[["date", "opening_move", "volume_ratio"]].merge(
        zzzzz_full[["date", "total_early_move", "volume_ratio"]], on="date", suffixes=("_uuuuu", "_zzzzz"))
    print(f"  n = {len(merged_uz)} shared days")
    r_thresh, _ = stats.pearsonr(merged_uz["volume_ratio_uuuuu"], merged_uz["volume_ratio_zzzzz"])
    print(f"  UUUUU's own volume_ratio vs. ZZZZZ's own volume_ratio: r={r_thresh:+.6f} "
          f"({'IDENTICAL by construction' if r_thresh > 0.999 else 'differ'})")
    print("  ZZZZZ's own predictor (total_early_move) is YYYYY's own predictor; ZZZZZ's own qualifying "
          "condition (low volume) is UUUUU's own qualifying condition -- ZZZZZ is NOT an independent 4th "
          "signal, it is the explicit INTERSECTION of UUUUU's own filter and YYYYY's own predictor, by design.")

    print(f"\n{'='*90}\n2. Predictor correlation on shared qualifying days (UUUUU's opening_move vs. YYYYY's total_early_move)\n{'='*90}")
    merged_uy = uuuuu_full[uuuuu_full["uuuuu_qualifies"]][["date", "opening_move"]].merge(
        yyyyy_panel[["date", "total_early_move"]], on="date")
    r_uy, p_uy = stats.pearsonr(merged_uy["opening_move"], merged_uy["total_early_move"])
    print(f"  n = {len(merged_uy)} days where UUUUU qualifies (low volume)")
    print(f"  opening_move vs. total_early_move: r={r_uy:+.4f}  p={p_uy:.4g}")
    print(f"  (total_early_move = overnight_gap + opening_move, so this correlation is mechanically bounded "
          f"below 1.0 only by how much the overnight_gap component varies independently of opening_move)")

    print(f"\n{'='*90}\n3. Day-set overlap -- does XXXXX's own streak-qualifying day tend to ALSO be a low-volume-opening day?\n{'='*90}")
    merged_all = uuuuu_full[["date", "uuuuu_qualifies"]].merge(
        streak_panel[["date", "xxxxx_qualifies"]], on="date", how="inner")
    print(f"  n = {len(merged_all)} shared days")
    both = (merged_all["uuuuu_qualifies"] & merged_all["xxxxx_qualifies"]).mean()
    uuuuu_rate = merged_all["uuuuu_qualifies"].mean()
    xxxxx_rate = merged_all["xxxxx_qualifies"].mean()
    expected_if_independent = uuuuu_rate * xxxxx_rate
    print(f"  P(UUUUU qualifies) = {uuuuu_rate:.1%}   P(XXXXX qualifies) = {xxxxx_rate:.1%}")
    print(f"  P(BOTH qualify) = {both:.1%}   (expected if independent: {expected_if_independent:.1%})")
    print(f"  {'Positively associated (co-occur more than chance)' if both > expected_if_independent * 1.1 else 'Negatively associated' if both < expected_if_independent * 0.9 else 'Essentially independent day-sets'}")

    print(f"\n{'='*90}\n4. Correlation between XXXXX's own predictor (streak length/sign) and UUUUU's own predictor (opening_move), on shared days\n{'='*90}")
    merged_ux = uuuuu_full[["date", "opening_move"]].merge(
        streak_panel[["date", "prior_streak_sign", "prior_streak_len"]], on="date", how="inner")
    r_ux, p_ux = stats.pearsonr(merged_ux["opening_move"], merged_ux["prior_streak_sign"])
    print(f"  n = {len(merged_ux)}")
    print(f"  opening_move vs. prior_streak_sign: r={r_ux:+.4f}  p={p_ux:.4g}  "
          f"(near zero expected -- streak_sign is about the PRIOR days' direction, opening_move is TODAY's own)")


if __name__ == "__main__":
    main()
