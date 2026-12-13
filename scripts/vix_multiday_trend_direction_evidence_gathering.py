"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does VIX's own recent multi-day TREND (a
5-trading-day rate of change, "de-risking" vs. "re-risking") predict MNQ's
own forward RTH direction -- genuinely distinct from every already-closed
VIX construction on this project, all of which tested either a SPIKE
(H_III), a LEVEL (H_XXXX, forward RANGE not direction), or a regime FILTER
(H_CCC) -- never a multi-day directional TREND predicting MNQ's own forward
DIRECTION.

Mechanism (0.6): a sustained multi-day DECLINE in VIX reflects genuinely
building risk appetite/complacency (de-risking of hedges, falling demand
for downside protection) that plausibly continues to support equity-index
strength over the following session(s); a sustained multi-day RISE reflects
building anxiety/hedging demand, plausibly continuing to weigh on equity-
index direction. Predicted sign: NEGATIVE correlation between vix_change
and MNQ's own forward move (VIX up -> MNQ down; VIX down -> MNQ up). Named
loser: an equity-index participant ignoring the multi-day trajectory of
options-market-implied fear, trading only on price action while a genuine,
already-building risk-appetite shift is visible in VIX's own trend.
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

VIX_PATH = "data/external_macro/fred_vixcls.csv"
SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched
VIX_TREND_DAYS = 5


def load_vix() -> pd.DataFrame:
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix["vix_change_5d"] = (vix["VIXCLS"] - vix["VIXCLS"].shift(VIX_TREND_DAYS)) / vix["VIXCLS"].shift(VIX_TREND_DAYS)
    return vix.dropna(subset=["vix_change_5d"])


def build_mnq_daily_moves(rth: pd.DataFrame) -> pd.Series:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        rows.append({"date": d, "rth_move": day_bars["close"].iloc[-1] - day_bars["open"].iloc[0]})
    daily = pd.DataFrame(rows).sort_values("date").reset_index(drop=True)
    return daily.set_index("date")["rth_move"]


def build_panel(vix: pd.DataFrame, mnq_moves: pd.Series) -> pd.DataFrame:
    mnq_dates = pd.to_datetime(mnq_moves.index)
    rows = []
    for _, row in vix.iterrows():
        later = mnq_dates[mnq_dates > pd.Timestamp(row["observation_date"])]
        if len(later) == 0:
            continue
        next_day = later[0]
        rows.append({
            "vix_date": row["observation_date"],
            "vix_change_5d": row["vix_change_5d"],
            "fwd_rth_move": float(mnq_moves.loc[next_day.date()]),
        })
    return pd.DataFrame(rows)


def _self_test():
    vix = pd.DataFrame({
        "observation_date": pd.date_range("2023-01-02", periods=8, freq="B"),
        "VIXCLS": [20.0, 19.0, 18.0, 17.0, 16.0, 10.0, 10.5, 11.0],  # sharp 5-day decline into row index 5
    })
    vix["vix_change_5d"] = (vix["VIXCLS"] - vix["VIXCLS"].shift(VIX_TREND_DAYS)) / vix["VIXCLS"].shift(VIX_TREND_DAYS)
    vix = vix.dropna(subset=["vix_change_5d"])
    assert len(vix) == 3, vix
    # row index 5 (the 6th business day): VIX fell from 20.0 (5 rows earlier) to 10.0 -> change = -0.5
    row5 = vix.iloc[0]
    assert abs(row5["vix_change_5d"] - (-0.5)) < 1e-9, row5["vix_change_5d"]

    mnq_moves = pd.Series(
        [1.0, 2.0, 3.0],
        index=[date(2023, 1, 11), date(2023, 1, 12), date(2023, 1, 13)],
    )
    panel = build_panel(vix, mnq_moves)
    assert len(panel) == 3, panel

    print("Self-test passed (VIX 5-day trend construction and MNQ next-day alignment verified structurally).")


def main():
    _self_test()

    print("\nLoading VIX (already-owned FRED series)...")
    vix = load_vix()
    vix_dev = vix[(vix["observation_date"] >= pd.Timestamp(SAMPLE_START)) &
                  (vix["observation_date"] <= pd.Timestamp(DEV_END))]

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    mnq_moves = build_mnq_daily_moves(rth)

    panel = build_panel(vix_dev, mnq_moves)
    print(f"  n = {len(panel)} paired observations")

    print(f"\n{'='*90}\nUnconditioned (FULL SAMPLE): vix_change_5d -> MNQ forward rth_move (predicted NEGATIVE)\n{'='*90}")
    r_all, p_all = stats.pearsonr(panel["vix_change_5d"], panel["fwd_rth_move"])
    print(f"  r={r_all:+.4f}  p={p_all:.4f}  n={len(panel)}")

    print(f"\n{'='*90}\nYear-by-year robustness check (learned from H_WWWWW -- checking BEFORE any decision to pre-register)\n{'='*90}")
    panel2 = panel.copy()
    panel2["year"] = pd.to_datetime(panel2["vix_date"]).dt.year
    for yr, grp in panel2.groupby("year"):
        r_y, p_y = stats.pearsonr(grp["vix_change_5d"], grp["fwd_rth_move"])
        print(f"  {yr}: n={len(grp)}  r={r_y:+.4f}  p={p_y:.4f}")


if __name__ == "__main__":
    main()
