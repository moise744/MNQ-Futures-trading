"""H_S -- Trailing stop + CONTINUOUS inverse-volatility sizing (no binary
skip). Owner-directed continuation of the risk-management audit
("think deeper and avoid mistakes and errors, and think in all angles",
2026-09-21): Check 2 of `hs_combined_design_audit.py` found, by actually
testing rather than reasoning about it, that continuous inverse-vol
sizing (scale EVERY trade's own size inversely to causal_vol, never skip
any signal) produces a HIGHER total dollar return than the binary
FILTER (skip HIGH-vol signals entirely) -- correcting an earlier,
untested assumption in this session's own prior round that continuous
sizing "probably wouldn't beat" the binary filter. This formalizes the
natural next combination: does stacking continuous sizing UNDER the
already-adopted trailing stop (v22.421) beat every design tested so
far?

H_S's own entry signal and the trailing-stop mechanism are both
entirely unmodified -- only the per-trade position-size multiplier
changes, applied to gross_usd only (a genuine "trade smaller/larger"
simulation, not a change to stop/exit behavior).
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
from scripts.phase8_hypothesis_s_atr_stop_comparison import POINT_VALUE_USD
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END, summarize
from scripts.hs_combined_design_audit import build_signals, DEV_END

HOLD_BARS = 5
ARM_THRESHOLD = 1.0
TRAIL_DIST = 1.0


def build_trades_trail_plus_sizing(eff: pd.DataFrame, profile: pd.DataFrame, size_fn=None) -> pd.DataFrame:
    """Continuous trailing stop (identical mechanism to v22.421), applied
    to EVERY signal (no binary vol skip). size_fn(bet)->float scales
    gross_usd only -- stop/trail behavior is unaffected by sizing, matching
    the already-established convention from hs_combined_design_audit.py."""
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
        stop = float(bet["stop_atr"])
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


def _self_test():
    """Boundary case: two identical trades (same entry/exit path), the
    only difference is a size multiplier of 2.0x vs 0.5x on the second --
    gross_usd must scale linearly and the stop/trail behavior (hold_days,
    was_stopped) must be UNAFFECTED by sizing."""
    profile = pd.DataFrame({
        "high":   [100.0, 112.0, 122.0, 132.0, 132.0, 132.0],
        "low":    [100.0, 108.0, 118.0, 128.0, 128.0, 128.0],
        "close":  [100.0, 110.0, 120.0, 130.0, 130.0, 130.0],
        "date_only": pd.to_datetime(["2020-01-01", "2020-01-02", "2020-01-03",
                                      "2020-01-04", "2020-01-05", "2020-01-06"]).date,
    })
    eff = pd.DataFrame({
        "row_idx": [0], "close": [100.0], "atr": [10.0],
        "stop_atr": [80.0], "date_only": [profile["date_only"].iloc[0]],
        "is_high_vol": [False],
    })
    base = build_trades_trail_plus_sizing(eff, profile, size_fn=None)
    scaled = build_trades_trail_plus_sizing(eff, profile, size_fn=lambda bet: 2.0)
    assert len(base) == 1 and len(scaled) == 1
    assert base.iloc[0]["hold_days"] == scaled.iloc[0]["hold_days"], "sizing must not change hold_days"
    assert base.iloc[0]["was_stopped"] == scaled.iloc[0]["was_stopped"] == False
    assert abs(scaled.iloc[0]["gross_usd"] - 2.0 * base.iloc[0]["gross_usd"]) < 1e-9, (
        f"expected gross_usd to scale linearly with the size multiplier: "
        f"base={base.iloc[0]['gross_usd']}, scaled={scaled.iloc[0]['gross_usd']}"
    )
    print("Self-test passed (sizing scales gross_usd linearly, never affects stop/trail behavior).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {SAMPLE_START} -> {SAMPLE_END} ...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)
    eff, profile = build_signals(profile)
    mean_vol = eff["causal_vol"].mean()

    def inv_vol_size(bet):
        return float(mean_vol / bet["causal_vol"])

    print(f"Effective H_S signals (ALL, no binary skip): {len(eff)}\n")

    print("=" * 95)
    print("Trailing stop @ 1.0x ATR, ALL trades, EQUAL size (reference -- no vol adjustment at all)")
    print("=" * 95)
    trail_only = build_trades_trail_plus_sizing(eff, profile, size_fn=None)
    summarize("trail-only, no sizing", trail_only)

    print(f"\n{'='*95}")
    print("Trailing stop @ 1.0x ATR + CONTINUOUS inverse-volatility sizing (no skip)")
    print("=" * 95)
    trail_plus_size = build_trades_trail_plus_sizing(eff, profile, size_fn=inv_vol_size)
    summarize("trail + continuous inverse-vol sizing", trail_plus_size)

    print(f"\n{'='*95}")
    print("TWO-GATE SPLIT (dev 2020-2022 / validation 2023-2025) -- same boundary as the")
    print("combined-design audit, checked here for the FIRST time on this specific combination")
    print("=" * 95)
    dev = trail_plus_size[trail_plus_size["exit_date"] <= pd.Timestamp(DEV_END)]
    val = trail_plus_size[trail_plus_size["exit_date"] > pd.Timestamp(DEV_END)]
    summarize("  POOLED    ", trail_plus_size)
    summarize("  DEV       ", dev)
    summarize("  VALIDATION", val)

    print(f"\n{'='*95}")
    print("Year-by-year (trail + continuous sizing)")
    print("=" * 95)
    d = trail_plus_size.copy()
    d["yr"] = d["exit_date"].dt.year
    for yr in sorted(d["yr"].unique()):
        sub = d[d["yr"] == yr]
        dd_yr = (sub["gross_usd"].cumsum() - sub["gross_usd"].cumsum().cummax()).min()
        print(f"  {yr}: total=${sub['gross_usd'].sum():+,.2f}  n={len(sub)}  "
              f"win={100*(sub['gross_usd']>0).mean():.1f}%  intra-year max_dd=${dd_yr:+,.2f}")

    print(f"\n{'='*95}")
    print("Monthly consistency")
    print("=" * 95)
    dd = trail_plus_size.copy()
    dd["ym"] = dd["exit_date"].dt.to_period("M")
    m = dd.groupby("ym")["gross_usd"].sum()
    pos, neg = (m > 0).sum(), (m < 0).sum()
    print(f"  {len(m)} months, {pos} pos ({100*pos/len(m):.1f}%), {neg} losing ({100*neg/len(m):.1f}%), "
          f"worst=${m.min():+,.2f}, best=${m.max():+,.2f}")

    print(f"\n{'='*95}")
    print("Size-multiplier sanity check (mean_vol / causal_vol) -- confirms no extreme/unbounded")
    print("sizing on unusually calm days")
    print("=" * 95)
    mult_series = mean_vol / eff["causal_vol"]
    print(mult_series.describe().to_string())


if __name__ == "__main__":
    main()
