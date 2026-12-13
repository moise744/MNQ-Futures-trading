"""Budget-free characterization (RESEARCH_RULES.md 0.14/0.20) -- Part 1: effect
size, frequency, distribution, and economic significance for the 4
established MNQ directional candidates (H_UUUUU, H_XXXXX, H_YYYYY,
H_ZZZZZ). NOT a new hypothesis test, NOT logged against the (fully
exhausted) MNQ variant budget, NOT a threshold change of any kind --
every candidate's own already-frozen construction (signal definition,
threshold, target) is reused byte-for-byte. Uses the FULL 2020-2024
sample (dev+validation combined) for maximum descriptive power, since
this is purely descriptive characterization, not a fresh statistical
test of any hypothesis.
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
DEV_END = date(2023, 12, 31)  # for computing the FROZEN thresholds (dev-derived), never re-derived on full sample
STREAK_THRESHOLD = 3

# MNQ's own established cost-tier convention (RESEARCH_RULES.md 0.4; LOW/MEDIUM/HIGH = 0.5/1.0/2.0pt round-trip,
# $2/point contract multiplier -- reused verbatim from Monday-RTH's and H_S's own cost-viability work).
COST_TIERS = {"LOW (0.5pt RT)": 0.5, "MEDIUM (1.0pt RT)": 1.0, "HIGH (2.0pt RT)": 2.0}
POINT_VALUE_USD = 2.0


def describe(label: str, aligned_values: pd.Series, n_years: float = 5.0):
    """`aligned_values` must ALREADY be signed so that a positive number
    means "the trade that follows the signal's own predicted direction
    made money" -- i.e. sign(predictor) * outcome, exactly matching
    H_XXXXX's own established `aligned_move` convention. Using the raw,
    unconditioned outcome (not aligned to the predictor's own sign) would
    conflate "signal said up" days with "signal said down" days into one
    average, diluting the true tradable effect size -- caught and
    corrected before this analysis was trusted."""
    values = aligned_values.dropna()
    n = len(values)
    mean = values.mean()
    median = values.median()
    std = values.std()
    win_rate = (values > 0).mean() * 100
    skew = stats.skew(values)
    predicted_sign = 1  # aligned_values are already oriented so >0 == a winning, correctly-directed trade

    print(f"\n{'='*90}\n{label}\n{'='*90}")
    print(f"  n = {n} qualifying days over ~{n_years:.1f} years  (~{n / n_years:.1f}/year, "
          f"~{n / (n_years * 52):.2f}/week)")
    print(f"  Mean move (predicted direction, points): {mean:+.3f}pt")
    print(f"  Median move: {median:+.3f}pt   Std: {std:.3f}pt   Skew: {skew:+.3f}")
    print(f"  Win rate (correctly-signed outcome days): {win_rate:.1f}%")
    print(f"  Min / Max: {values.min():+.3f} / {values.max():+.3f}pt")

    # Economic significance after realistic MNQ round-trip costs.
    print(f"  --- Economic significance (net of realistic MNQ round-trip cost) ---")
    for tier_name, tier_cost in COST_TIERS.items():
        net_mean = mean - tier_cost if mean > 0 else mean + tier_cost
        clears = abs(net_mean) > 0 and np.sign(net_mean) == predicted_sign
        print(f"    {tier_name}: net mean = {net_mean:+.3f}pt (${net_mean * POINT_VALUE_USD:+.2f}/contract)  "
              f"{'still clears cost' if clears else 'DOES NOT clear cost'}")

    # Distribution shape -- is the mean driven by a few outliers?
    trimmed_mean = stats.trim_mean(values, 0.1)  # trim top/bottom 10%
    print(f"  Trimmed mean (middle 80%, outlier-robust): {trimmed_mean:+.3f}pt "
          f"(vs. raw mean {mean:+.3f}pt -- {'similar, NOT outlier-driven' if abs(trimmed_mean - mean) < 0.3*abs(mean) else 'meaningfully different, watch for outlier influence'})")
    top_decile_contribution = values[values.rank(pct=True) > 0.9].sum() / values.sum()
    worst_decile = values[values.rank(pct=True) < 0.1]
    print(f"  Share of total sum contributed by the best (top) 10% of days: {100*top_decile_contribution:.1f}%")
    print(f"  Worst 10% of days: mean={worst_decile.mean():+.3f}pt, sum={worst_decile.sum():+.3f}pt "
          f"({100*worst_decile.sum()/values.sum():.1f}% of total sum)")
    print(f"  Median-vs-mean check: median={median:+.3f}pt vs mean={mean:+.3f}pt -- "
          f"{'the TYPICAL day looks meaningfully BETTER than the average' if median > mean + 1.0 else 'consistent, mean is a fair summary'}")

    return {"label": label, "n": n, "mean": mean, "median": median, "std": std, "win_rate": win_rate,
            "skew": skew, "values": values}


def main():
    print("Loading MNQ full 2020-2024 RTH bars (for descriptive characterization only)...")
    rth = build_rth_bars(FULL_START, FULL_END)
    rth_dev = build_rth_bars(FULL_START, DEV_END)

    # --- H_UUUUU: opening_move within low-relative-volume subset, predicting rest_move (positive) ---
    uuuuu_dev = build_uuuuu_raw_panel(rth_dev)
    uuuuu_dev["volume_ratio"] = causal_rolling_ratio(uuuuu_dev["opening_volume"], ROLLING_WINDOW)
    frozen_uuuuu_threshold = uuuuu_dev.dropna(subset=["volume_ratio"])["volume_ratio"].median()

    uuuuu_full = build_uuuuu_raw_panel(rth)
    uuuuu_full["volume_ratio"] = causal_rolling_ratio(uuuuu_full["opening_volume"], ROLLING_WINDOW)
    uuuuu_full = uuuuu_full.dropna(subset=["volume_ratio"])
    uuuuu_low = uuuuu_full[uuuuu_full["volume_ratio"] < frozen_uuuuu_threshold].copy()
    # Aligned to the PREDICTOR's own sign (opening_move), exactly like H_XXXXX's own aligned_move convention --
    # trading WITH whichever direction the opening move itself pointed, not the raw unconditioned outcome.
    uuuuu_low["aligned_move"] = np.sign(uuuuu_low["opening_move"]) * uuuuu_low["rest_move"]
    res_uuuuu = describe("H_UUUUU (opening move, low-relative-volume) -> aligned rest_move", uuuuu_low["aligned_move"])

    # --- H_XXXXX: long-streak (>=3) subset. IMPORTANT SIGN FIX: H_XXXXX's own `aligned_move` convention is
    # `prior_streak_sign * rth_move`, PREDICTED NEGATIVE (a reversal AGAINST the streak). That is the
    # opposite orientation from "positive = winning trade" used for the other 3 candidates -- the actual
    # TRADE here bets AGAINST the streak direction, so trade P&L = -1 * aligned_move. Caught by comparing
    # this script's own first-draft win-rate output (47.0%, i.e. checking the WRONG/continuation direction)
    # against the already-established, already-reported win rate for this candidate before trusting it --
    # fixed here so all 4 candidates report on the same "positive = winning trade" basis.
    daily_moves = build_daily_moves(rth)
    streak_panel = build_streak_panel(daily_moves).copy()
    streak_panel["trade_pnl"] = -streak_panel["aligned_move"]  # the reversal TRADE's own P&L, positive = win
    xxxxx_long = streak_panel[streak_panel["prior_streak_len"] >= STREAK_THRESHOLD]
    res_xxxxx = describe("H_XXXXX (streak length >=3, reversal TRADE P&L)", xxxxx_long["trade_pnl"])

    # --- H_YYYYY: total_early_move, full sample, aligned to the predictor's own sign ---
    daily_yyyyy = build_mnq_daily_panel(rth)
    full_minute = load_continuous_front_month(start=FULL_START - timedelta(days=10), end=FULL_END)
    full_minute = build_corrected_trading_date(full_minute)
    gaps = build_overnight_gaps(full_minute, daily_yyyyy)
    yyyyy_panel = build_yyyyy_panel(daily_yyyyy, gaps).copy()
    yyyyy_panel["aligned_move"] = np.sign(yyyyy_panel["total_early_move"]) * yyyyy_panel["rest_move"]
    res_yyyyy = describe("H_YYYYY (total early move, full sample) -> aligned rest_move", yyyyy_panel["aligned_move"])

    # --- H_ZZZZZ: total_early_move within low-relative-volume subset, aligned to the predictor's own sign ---
    zzzzz_dev = build_zzzzz_panel(FULL_START, DEV_END, FULL_START - timedelta(days=10), DEV_END)
    frozen_zzzzz_threshold = zzzzz_dev["volume_ratio"].median()
    zzzzz_full = build_zzzzz_panel(FULL_START, FULL_END, FULL_START - timedelta(days=10), FULL_END)
    zzzzz_low = zzzzz_full[zzzzz_full["volume_ratio"] < frozen_zzzzz_threshold].copy()
    zzzzz_low["aligned_move"] = np.sign(zzzzz_low["total_early_move"]) * zzzzz_low["rest_move"]
    res_zzzzz = describe("H_ZZZZZ (total early move, low-relative-volume) -> aligned rest_move", zzzzz_low["aligned_move"])

    print(f"\n{'='*90}\nSUMMARY TABLE\n{'='*90}")
    for r in [res_uuuuu, res_xxxxx, res_yyyyy, res_zzzzz]:
        print(f"  {r['label'][:55]:<55}  n={r['n']:>5}  mean={r['mean']:+7.3f}pt  "
              f"median={r['median']:+7.3f}pt  win%={r['win_rate']:5.1f}%  skew={r['skew']:+.2f}")


if __name__ == "__main__":
    main()
