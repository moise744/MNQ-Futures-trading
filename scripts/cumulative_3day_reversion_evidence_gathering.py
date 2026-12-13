"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does MNQ's own cumulative 3-trading-day
price change (close-to-close over the past 3 days, a smoothed short-run
move, not a single day's own return and not a streak-length count)
predict reversal the following day -- a full-sample, continuous test
deliberately chosen for maximum statistical power, learning directly from
this session's own repeated experience that subset-based constructions
(H_VVVVV, H_XXXXX) leave validation blocks too thin to resolve a real
effect.

Genuinely distinct from every already-closed construction:
- The raw AR(1) daily-return autocorrelation (a SINGLE day's own return,
  r=-0.0645 p=0.0387, itself weak) uses only yesterday's own 1-day move.
  This uses the cumulative 3-DAY move -- a smoother, less noisy summary of
  short-run direction than any single day, without requiring a discrete
  streak-length threshold (H_XXXXX's own >=3-CONSECUTIVE-SAME-SIGN-DAYS
  count) that shrinks the eligible sample to a rare subset. Every trading
  day has a well-defined 3-day cumulative return; no subsetting/threshold
  is needed at all here, unlike every other reversal-family candidate
  tested this session -- maximizing power on both dev and (critically)
  validation.
- H_WWWWW (close vs. own single-day VWAP) is a volume-weighted,
  WITHIN-day measure. This is a pure multi-day PRICE-change measure, no
  volume involved.
- Motivated by the accumulating pattern across this session's own already-
  closed reversal-family results (AR1 weak-but-real reversion; H_WWWWW's
  own dev-block reversion, later explained as concentrated in 2020;
  H_XXXXX's own streak-based reversion near-miss, correctly signed on
  both gates) -- a coherent, cross-construction lean toward mean reversion
  at the day-level, tested here with a genuinely new, full-power
  construction rather than a further variant of any single closed result.

Mechanism (0.6): a sustained 3-day directional move, even one not
qualifying as a strict same-sign streak (e.g., two strong up days and one
flat/mixed day), still represents an accumulation of short-run directional
pressure plausibly subject to the same participant-exhaustion dynamic
already reasoned through for H_XXXXX -- but captured continuously rather
than via a binary threshold, which should pick up graded exhaustion effects
a hard streak-length cutoff misses entirely. Named loser: a participant
extrapolating a multi-day run's own magnitude without discounting for the
accumulated one-sidedness of the capital that produced it.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched
LOOKBACK_DAYS = 3


def build_daily_closes(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        rows.append({
            "date": d,
            "rth_open": day_bars["open"].iloc[0],
            "rth_close": day_bars["close"].iloc[-1],
        })
    daily = pd.DataFrame(rows).sort_values("date").reset_index(drop=True)
    daily["rth_move"] = daily["rth_close"] - daily["rth_open"]
    return daily


def build_panel(daily: pd.DataFrame) -> pd.DataFrame:
    """For each day D: the cumulative close-to-close change over the
    LOOKBACK_DAYS trading days ending at D-1 (fully resolved before D's
    own RTH open), predicting day D's own forward move."""
    daily = daily.sort_values("date").reset_index(drop=True)
    daily["cum_3day_change"] = daily["rth_close"] - daily["rth_close"].shift(LOOKBACK_DAYS)
    daily["prior_cum_3day_change"] = daily["cum_3day_change"].shift(1)
    panel = daily.dropna(subset=["prior_cum_3day_change"]).reset_index(drop=True)
    return panel[["date", "prior_cum_3day_change", "rth_move"]]


def _self_test():
    # closes rising steadily +1.0/day for 8 days
    daily = pd.DataFrame({
        "date": pd.date_range("2023-01-02", periods=8, freq="B").date,
        "rth_open": [100.0, 101.0, 102.0, 103.0, 104.0, 105.0, 106.0, 107.0],
        "rth_close": [101.0, 102.0, 103.0, 104.0, 105.0, 106.0, 107.0, 108.0],
    })
    daily["rth_move"] = daily["rth_close"] - daily["rth_open"]
    panel = build_panel(daily)
    assert len(panel) > 0, panel
    # row for the day at index 5 (6th trading day): cum_3day_change ending at index 4 = close[4]-close[1]
    # = 105.0 - 102.0 = 3.0; shifted by 1 for "prior_cum_3day_change" at index 5 -> same as cum at idx 4.
    row = panel[panel["date"] == daily["date"].iloc[5]].iloc[0]
    assert abs(row["prior_cum_3day_change"] - 3.0) < 1e-9, row["prior_cum_3day_change"]

    print("Self-test passed (cumulative 3-day change construction verified structurally).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    daily = build_daily_closes(rth)
    panel = build_panel(daily)
    print(f"  n = {len(panel)} trading days (full sample, no subsetting)")

    print(f"\n{'='*90}\nUnconditioned (FULL SAMPLE): prior_cum_3day_change -> today's rth_move (predicted NEGATIVE, reversion)\n{'='*90}")
    r_all, p_all = stats.pearsonr(panel["prior_cum_3day_change"], panel["rth_move"])
    print(f"  r={r_all:+.4f}  p={p_all:.4f}  n={len(panel)}")

    print(f"\n{'='*90}\nYear-by-year robustness check (learned from H_WWWWW -- checking BEFORE any decision to pre-register)\n{'='*90}")
    panel2 = panel.copy()
    panel2["year"] = pd.to_datetime(panel2["date"]).dt.year
    for yr, grp in panel2.groupby("year"):
        r_y, p_y = stats.pearsonr(grp["prior_cum_3day_change"], grp["rth_move"])
        print(f"  {yr}: n={len(grp)}  r={r_y:+.4f}  p={p_y:.4f}")


if __name__ == "__main__":
    main()
