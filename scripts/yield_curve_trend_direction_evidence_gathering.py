"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does the US Treasury 2s10s yield curve
SPREAD's own recent 5-trading-day TREND (steepening vs. flattening) predict
MNQ's own forward RTH direction?

Genuinely distinct from every already-closed rates-channel construction on
this project (H_SS/H_TT/H_ZZ/H_GGG and the wider FFF/HHH/OOO/PPP/CC/W
family): all of those use a SINGLE yield series (DGS10, DGS2, or DFII10)
in LEVEL or single-series CHANGE form. This uses the SPREAD between two
already-owned series (DGS10 - DGS2, the classic 2s10s curve-shape measure)
and its own multi-day TREND -- a genuinely different, curve-SHAPE-focused
construction never used on this project before, testing whether MNQ
direction rather than reacts to a single rate's own level/change.

Mechanism (0.6): a STEEPENING 2s10s spread (rising, whether via front-end
yields falling on Fed-cut expectations or back-end yields rising on
stronger growth expectations) is generally read as a "risk-on"/normalizing
signal for equity-index sentiment in ordinary conditions; a FLATTENING or
further-INVERTING spread reflects building growth/recession concern,
plausibly weighing on equity-index direction. Predicted sign: POSITIVE
correlation between the spread's own 5-day change and MNQ's forward move.
Named loser: an equity-index participant ignoring the yield curve's own
recently-shifting shape while a genuine, already-visible macro-narrative
shift (steepening or flattening) has begun to unfold in the bond market.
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

DGS10_PATH = "data/external_macro/fred_dgs10.csv"
DGS2_PATH = "data/external_macro/fred_dgs2.csv"
SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched
SPREAD_TREND_DAYS = 5


def load_spread() -> pd.DataFrame:
    d10 = pd.read_csv(DGS10_PATH, parse_dates=["observation_date"]).rename(columns={"DGS10": "dgs10"})
    d2 = pd.read_csv(DGS2_PATH, parse_dates=["observation_date"]).rename(columns={"DGS2": "dgs2"})
    merged = d10.merge(d2, on="observation_date", how="inner").dropna()
    merged = merged.sort_values("observation_date").reset_index(drop=True)
    merged["spread"] = merged["dgs10"] - merged["dgs2"]
    merged["spread_change_5d"] = merged["spread"] - merged["spread"].shift(SPREAD_TREND_DAYS)
    return merged.dropna(subset=["spread_change_5d"])


def build_mnq_daily_moves(rth: pd.DataFrame) -> pd.Series:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        rows.append({"date": d, "rth_move": day_bars["close"].iloc[-1] - day_bars["open"].iloc[0]})
    daily = pd.DataFrame(rows).sort_values("date").reset_index(drop=True)
    return daily.set_index("date")["rth_move"]


def build_panel(spread: pd.DataFrame, mnq_moves: pd.Series) -> pd.DataFrame:
    mnq_dates = pd.to_datetime(mnq_moves.index)
    rows = []
    for _, row in spread.iterrows():
        later = mnq_dates[mnq_dates > pd.Timestamp(row["observation_date"])]
        if len(later) == 0:
            continue
        next_day = later[0]
        rows.append({
            "spread_date": row["observation_date"],
            "spread_change_5d": row["spread_change_5d"],
            "fwd_rth_move": float(mnq_moves.loc[next_day.date()]),
        })
    return pd.DataFrame(rows)


def _self_test():
    d10 = pd.DataFrame({
        "observation_date": pd.date_range("2023-01-02", periods=8, freq="B"),
        "DGS10": [4.0, 4.0, 4.0, 4.0, 4.0, 4.5, 4.5, 4.5],
    })
    d2 = pd.DataFrame({
        "observation_date": pd.date_range("2023-01-02", periods=8, freq="B"),
        "DGS2": [4.5, 4.5, 4.5, 4.5, 4.5, 4.5, 4.5, 4.5],
    })
    merged = d10.merge(d2, on="observation_date", how="inner")
    merged["spread"] = merged["DGS10"] - merged["DGS2"]
    merged["spread_change_5d"] = merged["spread"] - merged["spread"].shift(SPREAD_TREND_DAYS)
    merged = merged.dropna(subset=["spread_change_5d"])
    assert len(merged) == 3, merged
    # row index 5: spread went from -0.5 (5 rows earlier) to 0.0 -> change = +0.5 (steepening)
    row5 = merged.iloc[0]
    assert abs(row5["spread_change_5d"] - 0.5) < 1e-9, row5["spread_change_5d"]

    mnq_moves = pd.Series([1.0, 2.0, 3.0], index=[date(2023, 1, 11), date(2023, 1, 12), date(2023, 1, 13)])
    panel = build_panel(merged.rename(columns={}), mnq_moves)
    assert len(panel) == 3, panel

    print("Self-test passed (2s10s spread trend construction and MNQ next-day alignment verified structurally).")


def main():
    _self_test()

    print("\nLoading DGS10/DGS2 (already-owned FRED series)...")
    spread = load_spread()
    spread_dev = spread[(spread["observation_date"] >= pd.Timestamp(SAMPLE_START)) &
                         (spread["observation_date"] <= pd.Timestamp(DEV_END))]

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    mnq_moves = build_mnq_daily_moves(rth)

    panel = build_panel(spread_dev, mnq_moves)
    print(f"  n = {len(panel)} paired observations")

    print(f"\n{'='*90}\nUnconditioned (FULL SAMPLE): spread_change_5d -> MNQ forward rth_move (predicted POSITIVE)\n{'='*90}")
    r_all, p_all = stats.pearsonr(panel["spread_change_5d"], panel["fwd_rth_move"])
    print(f"  r={r_all:+.4f}  p={p_all:.4f}  n={len(panel)}")

    print(f"\n{'='*90}\nYear-by-year robustness check (learned from H_WWWWW -- checking BEFORE any decision to pre-register)\n{'='*90}")
    panel2 = panel.copy()
    panel2["year"] = pd.to_datetime(panel2["spread_date"]).dt.year
    for yr, grp in panel2.groupby("year"):
        r_y, p_y = stats.pearsonr(grp["spread_change_5d"], grp["fwd_rth_move"])
        print(f"  {yr}: n={len(grp)}  r={r_y:+.4f}  p={p_y:.4f}")


if __name__ == "__main__":
    main()
