"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does the TOTAL early directional move --
the overnight gap PLUS the opening 30-minute window's own move, combined
into a single continuous signal capturing "how far has the market already
moved by 10:00 ET" -- predict continuation into the rest of the RTH day?

A deliberately FULL-SAMPLE (no threshold, no subsetting) continuation
test, learning directly from this session's own repeated power problem:
every subset-conditioned construction tried so far (H_VVVVV, H_XXXXX, the
52-week-high tail subset) left the validation block too thin (n=53-116)
to resolve even a correctly-signed effect. This candidate uses every
single trading day, maximizing statistical power on both blocks.

Genuinely distinct from every already-closed construction:
- H_NN (overnight gap-fill REVERSION) tests the gap ALONE, predicting a
  60-minute reversion back toward the gap's own origin.
- H_UUUUU (opening-window move CONFIRMED BY relative volume) tests the
  opening window's own move ALONE, subset-conditioned on volume.
- Neither combines the two into a single cumulative "how far has price
  already traveled directionally by 10am" measure. A day can show a large
  overnight gap and a small opening move, a small gap and a large opening
  move, or both large and ALIGNED (a "gap-and-go" day, a well-known
  day-trading heuristic distinct from either piece alone) -- this
  candidate is the first to test the COMBINED early move as its own
  single continuous predictor.

Mechanism (0.6): a market that has already established a decisive
directional move by 10:00 ET, however that move was built up (overnight,
in the opening window, or both), reflects a larger, more established base
of committed directional capital than a market still near flat at that
point -- the "gap-and-go" pattern day traders reference informally,
tested here as a genuine, continuous, full-sample statistical claim rather
than an anecdotal heuristic. Named loser: a participant fading an already-
decisively-established early move on the assumption it must revert,
missing that the SIZE of the combined early move is itself informative
about how much committed capital is already positioned.
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date

SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched
OPENING_END = time(10, 0)


def build_mnq_daily_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        opening = day_bars[day_bars["ny_time"] < OPENING_END]
        rest = day_bars[day_bars["ny_time"] >= OPENING_END]
        if len(opening) < 15 or len(rest) < 60:
            continue
        rows.append({
            "date": d,
            "rth_open": opening["open"].iloc[0],
            "opening_move": opening["close"].iloc[-1] - opening["open"].iloc[0],
            "rest_move": rest["close"].iloc[-1] - rest["open"].iloc[0],
        })
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def build_overnight_gaps(full_minute: pd.DataFrame, daily: pd.DataFrame) -> pd.DataFrame:
    """Overnight gap = today's own RTH open minus the PRIOR trading day's
    own RTH close, using MNQ's own last available close before today's
    09:30 ET open (a strictly causal read)."""
    full_minute = full_minute.sort_index()
    ny_ts = full_minute.index.tz_convert("America/New_York")
    closes = full_minute["close"].to_numpy()

    dates = daily["date"].tolist()
    rows = []
    for i in range(1, len(dates)):
        today = dates[i]
        window_end = pd.Timestamp(today).tz_localize("America/New_York") + pd.Timedelta(hours=9, minutes=30)
        mask = ny_ts < window_end
        if mask.sum() == 0:
            continue
        prior_close = closes[mask][-1]
        rows.append({"date": today, "overnight_gap": daily["rth_open"].iloc[i] - prior_close})
    return pd.DataFrame(rows)


def build_panel(daily: pd.DataFrame, gaps: pd.DataFrame) -> pd.DataFrame:
    panel = daily.merge(gaps, on="date", how="inner")
    panel["total_early_move"] = panel["overnight_gap"] + panel["opening_move"]
    return panel[["date", "total_early_move", "rest_move"]]


def _self_test():
    daily = pd.DataFrame({
        "date": [date(2023, 1, 2), date(2023, 1, 3)],
        "rth_open": [100.0, 106.0],
        "opening_move": [2.0, -1.0],
        "rest_move": [5.0, -3.0],
    })
    gaps = pd.DataFrame({"date": [date(2023, 1, 3)], "overnight_gap": [1.0]})
    panel = build_panel(daily, gaps)
    assert len(panel) == 1, panel
    row = panel.iloc[0]
    assert abs(row["total_early_move"] - 0.0) < 1e-9, row["total_early_move"]  # 1.0 + (-1.0) = 0.0

    print("Self-test passed (combined overnight-gap + opening-move construction verified structurally).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    daily = build_mnq_daily_panel(rth)
    print(f"  n = {len(daily)} MNQ trading days")

    print("Loading MNQ full continuous series (RTH + overnight) for the gap...")
    full_minute = load_continuous_front_month(start=SAMPLE_START - pd.Timedelta(days=10), end=DEV_END)
    full_minute = build_corrected_trading_date(full_minute)
    gaps = build_overnight_gaps(full_minute, daily)

    panel = build_panel(daily, gaps)
    print(f"  n = {len(panel)} paired days (FULL SAMPLE, no subsetting)")

    print(f"\n{'='*90}\nUnconditioned (FULL SAMPLE): total_early_move -> rest_move (predicted POSITIVE, continuation)\n{'='*90}")
    r_all, p_all = stats.pearsonr(panel["total_early_move"], panel["rest_move"])
    print(f"  r={r_all:+.4f}  p={p_all:.4f}  n={len(panel)}")

    print(f"\n{'='*90}\nYear-by-year robustness check (learned from H_WWWWW -- checking BEFORE any decision to pre-register)\n{'='*90}")
    panel2 = panel.copy()
    panel2["year"] = pd.to_datetime(panel2["date"]).dt.year
    for yr, grp in panel2.groupby("year"):
        r_y, p_y = stats.pearsonr(grp["total_early_move"], grp["rest_move"])
        print(f"  {yr}: n={len(grp)}  r={r_y:+.4f}  p={p_y:.4f}")

    print(f"\n{'='*90}\nCross-check: does this add anything beyond opening_move alone (already tested, null on its own)?\n{'='*90}")
    r_open, p_open = stats.pearsonr(panel.merge(daily[["date", "opening_move"]], on="date")["opening_move"],
                                     panel["rest_move"])
    print(f"  (reference) opening_move alone -> rest_move: r={r_open:+.4f} p={p_open:.4f}")


if __name__ == "__main__":
    main()
