"""Robustness check on the H_S volatility-regime FILTER (v22.419): does
the finding depend on the exact trailing-rolling-window choice (120
trading days), or hold under reasonable perturbation? Part I Sec 11's
own threshold-artifact-risk discipline. Loads the corpus once, sweeps
the window, reuses the identical frozen signal/stop/vol-definition from
scripts/hs_volatility_regime_risk_management.py.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.phase8_hypothesis_s_atr_stop_comparison import wilder_atr, ATR_PERIOD, ATR_MULTIPLE, POINT_VALUE_USD
from scripts.phase8_hypothesis_s_full_correction_retest import MIN_GAP
from scripts.hs_volatility_regime_risk_management import build_trades, summarize, SAMPLE_START, SAMPLE_END, VOL_WINDOW

WINDOWS = [60, 90, 120, 150, 180]


def build_signals_with_window(profile: pd.DataFrame, roll_window: int) -> pd.DataFrame:
    profile = profile.copy()
    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]
    highs, lows, closes = profile["high"].to_numpy(), profile["low"].to_numpy(), profile["close"].to_numpy()
    profile["atr"] = wilder_atr(highs, lows, closes, ATR_PERIOD)

    daily_changes = np.r_[np.nan, np.diff(closes)]
    realized_vol = pd.Series(daily_changes).rolling(VOL_WINDOW).std().to_numpy()
    causal_vol = np.r_[np.nan, realized_vol[:-1]]
    profile["causal_vol"] = causal_vol

    vol_series = pd.Series(causal_vol)
    rolling_thresh = vol_series.rolling(roll_window).median().shift(1)
    profile["vol_thresh"] = rolling_thresh.to_numpy()
    profile["is_high_vol"] = profile["causal_vol"] >= profile["vol_thresh"]

    raw = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw["row_idx"] = raw["date_only"].map(idx_by_date)
    sel, last = [], -np.inf
    for _, row in raw.iterrows():
        if row["row_idx"] - last >= MIN_GAP:
            sel.append(row)
            last = row["row_idx"]
    eff = pd.DataFrame(sel).reset_index(drop=True).dropna(subset=["atr", "causal_vol", "vol_thresh"])
    eff["stop_atr"] = eff["close"] - ATR_MULTIPLE * eff["atr"]
    return eff


def main():
    print(f"Loading MNQ 1-minute continuous front-month, {SAMPLE_START} -> {SAMPLE_END} ...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)

    print(f"\n{'='*90}\nFILTER (LOW-vol only) ROBUSTNESS ACROSS ROLLING-WINDOW CHOICES\n{'='*90}")
    for w in WINDOWS:
        eff = build_signals_with_window(profile, w)
        tdf = build_trades(eff, profile)
        filtered = tdf[~tdf["is_high_vol"]].copy()
        label = f"window={w}d"
        print(f"\n{label}:")
        summarize("  BASELINE", tdf)
        summarize("  FILTER  ", filtered)


if __name__ == "__main__":
    main()
