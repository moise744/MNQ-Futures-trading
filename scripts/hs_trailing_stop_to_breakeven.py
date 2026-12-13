"""H_S -- Trailing stop-to-breakeven (owner-directed continuation of the
risk-management focus, 2026-09-21): "earn more when winning, lose less
when losing." Every stop design tested so far in this project's own
history (fixed 2x ATR live stop, hybrid ATR-floor, penetration-scaled --
all in PHASE8_...md) only ever addresses the LOSS side (how much a
losing trade can lose). None of them ever touch the WIN side -- once a
trade has already moved favorably, nothing protects that gain if price
later reverses all the way back through the original entry. This tests
a genuinely different lever: once a trade's own running favorable
excursion (MFE) crosses a threshold, ratchet the stop up to breakeven
(entry price) -- a winner can no longer become a loser, while a trade
that never goes favorably is entirely unaffected (the original 2x
ATR(14) stop still applies to it).

Conservative, causal, daily-bar convention: on each day, the CURRENT
(already-fixed-as-of-yesterday) stop is checked against that day's own
low FIRST; only if not stopped does that day's own high get used to
update the running MFE / potentially raise tomorrow's own stop level.
This avoids any same-bar look-ahead optimism.

Tested on BOTH the unfiltered BASELINE population and the now-recommended
FILTER (LOW-vol-regime-only) population from
reports/HS_VOLATILITY_REGIME_RISK_MANAGEMENT.md, since that is H_S's own
current standing execution design. H_S's own entry signal is entirely
unmodified -- this is a pure exit-side Stage 2 refinement.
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

HOLD_BARS = 5
MFE_THRESHOLDS = [0.5, 0.75, 1.0, 1.5]  # multiples of entry-time ATR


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


def _self_test():
    """Boundary case: a trade that reaches +1.0x ATR favorable on day 1,
    then reverses back through entry on day 2, must be stopped at
    BREAKEVEN (not the original, much wider stop) once the threshold has
    been crossed. A trade that never reaches the threshold must behave
    IDENTICALLY to the plain fixed-stop baseline.
    """
    entry = 100.0
    atr = 10.0
    orig_stop = entry - 2 * atr  # 80.0
    threshold = 1.0

    # Case 1: day 1 high = 112 (MFE = +12 >= 1.0*atr=10 -> stop ratchets to breakeven=100).
    # Day 2 low = 95 (below breakeven, above orig_stop) -- must exit at breakeven (100), not ride to orig_stop.
    day_highs = [112.0, 105.0]
    day_lows = [108.0, 95.0]
    day_closes = [110.0, 98.0]
    stop = orig_stop
    mfe = 0.0
    breakeven_armed = False
    exit_price = None
    for k in range(2):
        if day_lows[k] <= stop:
            exit_price = stop
            break
        mfe = max(mfe, day_highs[k] - entry)
        if not breakeven_armed and mfe >= threshold * atr:
            stop = max(stop, entry)  # ratchet to breakeven, never loosen
            breakeven_armed = True
    assert exit_price == 100.0, f"expected breakeven exit at 100.0, got {exit_price}"

    # Case 2: never reaches threshold (day highs only +5) -- must ride the ORIGINAL stop unchanged.
    day_highs2 = [105.0, 103.0]
    day_lows2 = [79.0, 90.0]  # day 1 low breaches the original stop (80)
    stop2 = orig_stop
    mfe2 = 0.0
    exit_price2 = None
    for k in range(2):
        if day_lows2[k] <= stop2:
            exit_price2 = stop2
            break
        mfe2 = max(mfe2, day_highs2[k] - entry)
        if mfe2 >= threshold * atr:
            stop2 = max(stop2, entry)
    assert exit_price2 == orig_stop, f"expected original-stop exit at {orig_stop}, got {exit_price2}"
    print("Self-test passed.")


def build_trades(eff: pd.DataFrame, profile: pd.DataFrame, threshold: float | None):
    """threshold=None means the plain baseline (no breakeven ratchet)."""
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
            if threshold is not None:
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
            "is_high_vol": bool(bet["is_high_vol"]),
        })
    tdf = pd.DataFrame(trades)
    if len(tdf):
        tdf["exit_date"] = pd.to_datetime(tdf["exit_date"])
    return tdf


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {SAMPLE_START} -> {SAMPLE_END} ...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)
    eff, profile = build_signals(profile)
    print(f"Effective H_S signals: {len(eff)}\n")

    baseline_all = build_trades(eff, profile, threshold=None)
    filter_pop = eff[~eff["is_high_vol"]].copy()

    print("=" * 90)
    print("ON THE FULL (BASELINE) SIGNAL POPULATION")
    print("=" * 90)
    summarize("no-breakeven baseline", baseline_all)
    for t in MFE_THRESHOLDS:
        tdf = build_trades(eff, profile, threshold=t)
        summarize(f"breakeven @ {t}x ATR", tdf)

    print(f"\n{'='*90}")
    print("ON THE RECOMMENDED FILTER (LOW-vol-regime-only) POPULATION")
    print("=" * 90)
    baseline_filt = build_trades(filter_pop, profile, threshold=None)
    summarize("no-breakeven FILTER baseline", baseline_filt)
    for t in MFE_THRESHOLDS:
        tdf = build_trades(filter_pop, profile, threshold=t)
        summarize(f"FILTER + breakeven @ {t}x ATR", tdf)


if __name__ == "__main__":
    main()
