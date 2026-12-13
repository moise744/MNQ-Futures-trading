"""FX & XAU/USD track, USD/JPY -- Discovery-phase evidence-gathering
(RESEARCH_RULES.md 0.15/0.20, budget-free, DEV-BLOCK ONLY, validation deliberately
NOT touched): a genuinely new INTRADAY interaction test, directly per the
owner's own "volatility regime x opening behavior" / "x time-of-day"
direction -- this track has been almost entirely daily/monthly-resolution
so far; this is the first intraday (1-minute) interaction test.

Mechanism: does USD/JPY's own NY-session opening-window directional move
persist more strongly into the rest of the session specifically on
HIGH-VIX days (more information/momentum-driven) vs LOW-VIX days
(choppier, more mean-reverting)? VIX regime known from the PRIOR trading
day's own close (no lookahead -- known well before the session opens).
"""
from __future__ import annotations

import sys
from datetime import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.fx_corpus import load_range
from scripts.usdjpy_vix_regime_directional_interaction_evidence_gathering import load_vix

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
OPEN_START = time(9, 30)
OPEN_END = time(10, 0)
SESSION_END = time(16, 0)


def build_ny_frame(df: pd.DataFrame) -> pd.DataFrame:
    ny_index = df["timestamp"].dt.tz_convert("America/New_York")
    out = df.copy()
    out["ny_time"] = ny_index.dt.time
    out["ny_date"] = ny_index.dt.date
    return out


def build_opening_persistence_panel(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_df in frame.groupby("ny_date"):
        opening = day_df[(day_df["ny_time"] >= OPEN_START) & (day_df["ny_time"] < OPEN_END)].sort_values("timestamp")
        rest = day_df[(day_df["ny_time"] >= OPEN_END) & (day_df["ny_time"] <= SESSION_END)].sort_values("timestamp")
        if len(opening) < 15 or len(rest) < 30:
            continue
        opening_move = opening["close"].iloc[-1] - opening["open"].iloc[0]
        rest_move = rest["close"].iloc[-1] - rest["open"].iloc[0]
        rows.append({"date": pd.Timestamp(d), "opening_move": opening_move, "rest_move": rest_move})
    return pd.DataFrame(rows)


def main():
    print("Loading VIX...")
    vix = load_vix()
    dev_vix_values = vix[(vix.index >= pd.Timestamp(DEV_START)) & (vix.index <= pd.Timestamp(DEV_END))]
    median_vix = float(dev_vix_values.median())
    print(f"Dev-block median VIX (frozen threshold, consistent with prior screens): {median_vix:.2f}")

    print(f"\nLoading USD/JPY 1-minute bars, dev block {DEV_START} -> {DEV_END} (validation NOT touched)...")
    df = load_range("usdjpy", DEV_START, DEV_END)
    frame = build_ny_frame(df)

    panel = build_opening_persistence_panel(frame)
    print(f"n = {len(panel)} qualifying days (opening 09:30-10:00 ET, rest 10:00-16:00 ET)")

    # VIX known from the prior trading day's own close (strictly before today's session).
    def prior_vix(d):
        before = vix.index[vix.index < d]
        if len(before) == 0:
            return np.nan
        return vix.loc[before[-1]]

    panel["prior_vix"] = panel["date"].apply(prior_vix)
    panel = panel.dropna(subset=["prior_vix"])

    # Unconditioned persistence check first (does opening move predict rest-of-day move at all?)
    r_all, p_all = stats.pearsonr(panel["opening_move"], panel["rest_move"])
    print(f"\nUnconditioned (all days): n={len(panel)}  r={r_all:+.4f}  p={p_all:.4f}")

    high = panel[panel["prior_vix"] >= median_vix]
    low = panel[panel["prior_vix"] < median_vix]

    for label, sub in [("HIGH-VIX days (prior close)", high), ("LOW-VIX days (prior close)", low)]:
        r, p = stats.pearsonr(sub["opening_move"], sub["rest_move"])
        print(f"  {label}: n={len(sub):5d}  r={r:+.4f}  p={p:.4f}")

    print("\n(Validation block deliberately NOT examined -- preserved genuinely blind for any future formal test.)")


if __name__ == "__main__":
    main()
