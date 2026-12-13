"""H_S risk-management chain -- an owner-directed AUDIT ("think deeper and
avoid mistakes and errors, and think in all angles") of the combined
design built up across v22.419-421 (volatility-regime FILTER + arm-and-
trail continuous stop @ 1.0x ATR), before any further lever is added.

Three checks, none of which have been run yet for the FINAL combined
design specifically:

  1. TWO-GATE SPLIT (Part I Sec 10, this project's own standing
     discipline everywhere else): every parameter choice so far (vol
     window=120d, arm threshold=1.0x ATR, trail distance=1.0x ATR) was
     selected by looking at results pooled across the FULL 2020-2025
     sample -- a real risk of in-sample overfitting across three
     compounding choices, never checked against an honest dev/validation
     split the way every other candidate in this program is. This
     re-runs the ALREADY-FROZEN combined design (parameters fixed, not
     re-tuned) separately on dev (2020-2022) and validation (2023-2025)
     to see if the improvement over the raw baseline holds in BOTH
     blocks independently, not merely pooled.

  2. CONTINUOUS (inverse-volatility) SIZING vs. the adopted BINARY
     filter -- tested by reasoning alone in the prior round, never
     actually run. Checks whether a continuous, always-on sizing scheme
     could beat the binary skip-HIGH-vol-entirely design.

  3. A trade-count / population reconciliation sanity check -- confirms
     the "194 signals -> 193 trades -> 101 FILTER trades" figures seen
     across different scripts this session are a genuine, understood
     edge effect (one signal falls off the end of the loaded corpus with
     no resolvable exit), not a silent bug.

H_S's own entry signal is entirely unmodified throughout.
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
from scripts.hs_volatility_regime_risk_management import (
    SAMPLE_START, SAMPLE_END, VOL_WINDOW, VOL_ROLL_QUANTILE_WINDOW, summarize,
)

DEV_END = date(2022, 12, 31)
HOLD_BARS = 5
ARM_THRESHOLD = 1.0
TRAIL_DIST = 1.0


def build_signals(profile: pd.DataFrame) -> pd.DataFrame:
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
    rolling_thresh = vol_series.rolling(VOL_ROLL_QUANTILE_WINDOW).median().shift(1)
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
    return eff, profile


def build_trades(eff: pd.DataFrame, profile: pd.DataFrame, mode: str, size_fn=None) -> pd.DataFrame:
    """mode in {'raw', 'filter_breakeven_trail'}. size_fn(bet)->float optional
    per-trade size multiplier, applied to gross_usd only (does not change
    stop behavior -- a genuine "trade smaller" simulation)."""
    highs = profile["high"].to_numpy()
    lows = profile["low"].to_numpy()
    closes = profile["close"].to_numpy()
    dates = profile["date_only"].to_numpy()
    n_days = len(profile)

    trades = []
    for _, bet in eff.iterrows():
        if mode == "filter_breakeven_trail" and bool(bet["is_high_vol"]):
            continue
        i0 = int(bet["row_idx"])
        entry_close = float(bet["close"])
        atr = float(bet["atr"])
        orig_stop = float(bet["stop_atr"])
        stop = orig_stop
        peak_high = entry_close
        armed = False
        exit_val, exit_offset = None, None
        for offset in range(1, HOLD_BARS + 1):
            i = i0 + offset
            if i >= n_days:
                break
            if lows[i] <= stop:
                exit_val, exit_offset = stop, offset
                break
            if mode == "filter_breakeven_trail":
                peak_high = max(peak_high, highs[i])
                mfe = peak_high - entry_close
                if not armed and mfe >= ARM_THRESHOLD * atr:
                    armed = True
                if armed:
                    stop = max(stop, entry_close, peak_high - TRAIL_DIST * atr)
        if exit_val is None:
            i = i0 + HOLD_BARS
            if i >= n_days:
                continue
            exit_val, exit_offset = closes[i], HOLD_BARS
        exit_date = dates[i0 + exit_offset]
        mult = size_fn(bet) if size_fn is not None else 1.0
        trades.append({
            "entry_date": bet["date_only"], "exit_date": exit_date,
            "hold_days": exit_offset, "was_stopped": exit_offset < HOLD_BARS,
            "gross_usd": (exit_val - entry_close) * POINT_VALUE_USD * mult,
            "is_high_vol": bool(bet["is_high_vol"]),
        })
    tdf = pd.DataFrame(trades)
    if len(tdf):
        tdf["exit_date"] = pd.to_datetime(tdf["exit_date"])
    return tdf


def split_summary(label: str, tdf: pd.DataFrame):
    if len(tdf) == 0:
        print(f"  {label}: no trades")
        return
    dev = tdf[tdf["exit_date"] <= pd.Timestamp(DEV_END)]
    val = tdf[tdf["exit_date"] > pd.Timestamp(DEV_END)]
    print(f"  {label}:")
    summarize("    POOLED   ", tdf)
    summarize("    DEV      ", dev)
    summarize("    VALIDATION", val)


def main():
    print(f"Loading MNQ 1-minute continuous front-month, {SAMPLE_START} -> {SAMPLE_END} ...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)
    eff, profile = build_signals(profile)
    print(f"Effective H_S signals: {len(eff)}\n")

    print("=" * 95)
    print("CHECK 1 -- TWO-GATE SPLIT: does the FROZEN combined design (window=120d, arm=1.0x, trail=1.0x)")
    print("           beat the raw baseline in BOTH dev (2020-2022) and validation (2023-2025) INDEPENDENTLY?")
    print("=" * 95)
    raw = build_trades(eff, profile, mode="raw")
    combined = build_trades(eff, profile, mode="filter_breakeven_trail")
    split_summary("RAW H_S (unfiltered, plain 2x ATR stop)", raw)
    split_summary("COMBINED (FILTER + arm/trail @ 1.0x ATR)", combined)

    print(f"\n{'='*95}")
    print("CHECK 2 -- CONTINUOUS (inverse-volatility) SIZING vs. the adopted BINARY filter")
    print("=" * 95)
    # Continuous size: inverse to causal_vol, normalized so the population-average multiplier is 1.0
    # (keeps totals comparable in dollar terms to the unfiltered baseline).
    mean_vol = eff["causal_vol"].mean()

    def inv_vol_size(bet):
        return float(mean_vol / bet["causal_vol"])

    cont = build_trades(eff, profile, mode="raw", size_fn=inv_vol_size)  # no stop change, no skip -- pure sizing
    summarize("Continuous inverse-vol sizing (no filter, no trail)", cont)
    binary_filter_only = build_trades(eff, profile, mode="raw")
    binary_filter_only = binary_filter_only[~binary_filter_only["is_high_vol"]]
    summarize("Binary FILTER only (skip HIGH-vol, no trail)", binary_filter_only)
    combined_no_trail = build_trades(eff, profile, mode="raw")
    combined_no_trail = combined_no_trail[~combined_no_trail["is_high_vol"]]

    print(f"\n{'='*95}")
    print("CHECK 3 -- TRADE-COUNT RECONCILIATION")
    print("=" * 95)
    print(f"  Signals with valid causal vol + rolling threshold: {len(eff)}")
    print(f"  Trades resolved (raw, mode='raw', no skip): {len(raw)}  "
          f"(dropped: {len(eff) - len(raw)} -- fall off the end of the loaded corpus, no resolvable exit)")
    print(f"  Of resolved trades: HIGH-vol={raw['is_high_vol'].sum()}  LOW-vol={(~raw['is_high_vol']).sum()}")
    print("  (Reconciles the 194-signals / 193-trades / 101-FILTER-trades figures seen in prior scripts:")
    print("   one signal near the end of the sample has no resolvable exit within the loaded corpus.)")


if __name__ == "__main__":
    main()
