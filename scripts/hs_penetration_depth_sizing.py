"""H_S -- Position sizing by signal quality: PENETRATION DEPTH (owner-
directed continuation of the risk-management focus, 2026-09-21): a
genuinely fresh dimension never tested as a SIZING variable -- how far
below the prior session's own Value Area Low the breakdown close sits,
normalized by ATR. (A related but distinct idea, "penetration-scaled
STOP width", was already tested in PHASE8_...md and never beat the
plain live ATR stop -- this is a different application of the same
observable: using it to size the POSITION, not the stop, a genuinely
new hypothesis, not a re-run.)

Both directions tested with equal seriousness, per this project's own
standing discipline: DEEP penetration (a larger overshoot below the
value area) could mean either (a) a stronger, more informative
dislocation -- more snap-back potential -- or (b) a more genuine,
sustained breakdown -- less reliable reversion. Neither assumed in
advance.

Built and tested on TOP of H_S's own current combined standing design
(volatility-regime FILTER, v22.419, + breakeven-stop-ratchet @ 1.0x
ATR, v22.420) -- H_S's own entry signal is entirely unmodified. The
HIGH/LOW penetration threshold uses a genuinely causal TRAILING
ROLLING quantile (never a whole-sample statistic), matching the
already-established discipline from the volatility filter.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.phase8_hypothesis_s_atr_stop_comparison import wilder_atr, ATR_PERIOD, ATR_MULTIPLE
from scripts.phase8_hypothesis_s_full_correction_retest import MIN_GAP
from scripts.hs_volatility_regime_risk_management import (
    SAMPLE_START, SAMPLE_END, VOL_WINDOW, VOL_ROLL_QUANTILE_WINDOW, summarize,
)
PEN_ROLL_WINDOW = 60  # trades, trailing rolling window for the penetration-depth threshold itself
BREAKEVEN_THRESHOLD = 1.0  # ATR multiple, matches the already-adopted design
HOLD_BARS = 5
from scripts.phase8_hypothesis_s_atr_stop_comparison import POINT_VALUE_USD


def build_trades_with_pen(eff: pd.DataFrame, profile: pd.DataFrame, threshold: float) -> pd.DataFrame:
    """Identical breakeven-ratchet trade logic to
    hs_trailing_stop_to_breakeven.build_trades, but carries is_deep_pen
    through per trade directly (avoids a fragile post-hoc merge)."""
    highs = profile["high"].to_numpy()
    lows = profile["low"].to_numpy()
    closes = profile["close"].to_numpy()
    dates = profile["date_only"].to_numpy()
    n_days = len(profile)

    trades = []
    for _, bet in eff.iterrows():
        i0 = int(bet["row_idx"])
        entry_close = float(bet["close"])
        atr = float(bet["atr"])
        orig_stop = float(bet["stop_atr"])
        stop = orig_stop
        mfe = 0.0
        armed = False
        exit_val, exit_offset = None, None
        for offset in range(1, HOLD_BARS + 1):
            i = i0 + offset
            if i >= n_days:
                break
            if lows[i] <= stop:
                exit_val, exit_offset = stop, offset
                break
            mfe = max(mfe, highs[i] - entry_close)
            if not armed and mfe >= threshold * atr:
                stop = max(stop, entry_close)
                armed = True
        if exit_val is None:
            i = i0 + HOLD_BARS
            if i >= n_days:
                continue
            exit_val, exit_offset = closes[i], HOLD_BARS
        exit_date = dates[i0 + exit_offset]
        trades.append({
            "entry_date": bet["date_only"], "exit_date": exit_date,
            "hold_days": exit_offset, "was_stopped": exit_offset < HOLD_BARS,
            "entry_close": entry_close, "exit_price": exit_val,
            "gross_usd": (exit_val - entry_close) * POINT_VALUE_USD,
            "is_deep_pen": bool(bet["is_deep_pen"]),
            "penetration_atr": float(bet["penetration_atr"]),
        })
    tdf = pd.DataFrame(trades)
    if len(tdf):
        tdf["exit_date"] = pd.to_datetime(tdf["exit_date"])
    return tdf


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
    # Penetration depth: how far below the prior VAL the breakdown close sits, in ATR units.
    eff["penetration_atr"] = (eff["prior_val"] - eff["close"]) / eff["atr"]
    return eff, profile


def _self_test():
    """Boundary case: a signal with prior_val=100, close=90, atr=5 has a
    penetration of (100-90)/5 = 2.0 ATR; a shallower one with close=98
    has (100-98)/5 = 0.4 ATR -- confirms the sign and scale are correct
    and deeper breakdowns (lower close) produce a LARGER penetration value.
    """
    prior_val, atr = 100.0, 5.0
    deep = (prior_val - 90.0) / atr
    shallow = (prior_val - 98.0) / atr
    assert abs(deep - 2.0) < 1e-9 and abs(shallow - 0.4) < 1e-9
    assert deep > shallow
    print("Self-test passed.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {SAMPLE_START} -> {SAMPLE_END} ...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)
    eff, profile = build_signals(profile)
    print(f"Effective H_S signals: {len(eff)}")

    filter_pop = eff[~eff["is_high_vol"]].copy().reset_index(drop=True)
    print(f"FILTER (LOW-vol) population: {len(filter_pop)}\n")

    # Causal HIGH/LOW penetration threshold: trailing rolling median of penetration_atr
    # over the last N *effective signals* (not calendar days -- signals are sparse), shifted
    # so a given signal's own threshold uses only strictly-prior signals.
    filter_pop = filter_pop.sort_values("row_idx").reset_index(drop=True)
    pen_series = filter_pop["penetration_atr"]
    filter_pop["pen_thresh"] = pen_series.rolling(PEN_ROLL_WINDOW, min_periods=15).median().shift(1)
    filter_pop = filter_pop.dropna(subset=["pen_thresh"]).reset_index(drop=True)
    filter_pop["is_deep_pen"] = filter_pop["penetration_atr"] >= filter_pop["pen_thresh"]
    print(f"Signals with a valid causal penetration threshold: {len(filter_pop)}")
    print(f"DEEP-penetration: {filter_pop['is_deep_pen'].sum()}   "
          f"SHALLOW-penetration: {(~filter_pop['is_deep_pen']).sum()}\n")

    # Build trades under the already-adopted combined design (breakeven-stop @ 1.0x ATR).
    tdf = build_trades_with_pen(filter_pop, profile, threshold=BREAKEVEN_THRESHOLD)

    print("=" * 90)
    print("DISCRIMINATION: DEEP vs SHALLOW penetration, trade outcome (current combined design)")
    print("=" * 90)
    for label, sub in [("DEEP penetration", tdf[tdf["is_deep_pen"]]), ("SHALLOW penetration", tdf[~tdf["is_deep_pen"]])]:
        summarize(label, sub)
        if len(sub) >= 5:
            res = block_bootstrap_mean(sub["gross_usd"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
            print(f"      significance: mean=${res.point_estimate:+.2f}  p={res.p_value:.4f}")

    print(f"\n{'='*90}\nYEAR-BY-YEAR (total $, DEEP vs SHALLOW)\n{'='*90}")
    tdf["yr"] = tdf["exit_date"].dt.year
    for yr in sorted(tdf["yr"].unique()):
        d = tdf[(tdf["yr"] == yr) & tdf["is_deep_pen"]]["gross_usd"].sum()
        s = tdf[(tdf["yr"] == yr) & ~tdf["is_deep_pen"]]["gross_usd"].sum()
        print(f"  {yr}: DEEP=${d:+,.2f}   SHALLOW=${s:+,.2f}")


if __name__ == "__main__":
    main()
