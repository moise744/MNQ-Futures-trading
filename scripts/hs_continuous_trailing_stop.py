"""H_S -- Continuous trailing stop (owner-directed continuation of the
risk-management focus, 2026-09-21): a genuine refinement of the already-
adopted breakeven-ratchet (v22.420), which SNAPS the stop to breakeven
once armed and then freezes it there forever -- giving up all further
upside protection on a trade that keeps extending well past the arming
threshold. This tests whether letting the stop keep CLIMBING behind the
trade's own running peak (a fixed ATR distance back from the high-water
mark, never loosening) captures more of a big favorable move (targets
"earn more when winning" directly) while still protecting most of any
already-banked gain (targets "lose less when losing").

Built on top of H_S's own current standing design (volatility-regime
FILTER, v22.419); H_S's own entry signal is entirely unmodified. Same
conservative, causal daily-bar convention as the breakeven test: each
day's own low is checked against the stop as fixed at the END of the
prior day, before that day's own high can raise the trail further.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.phase8_hypothesis_s_atr_stop_comparison import POINT_VALUE_USD
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END, summarize
from scripts.hs_trailing_stop_to_breakeven import build_signals, _self_test as _breakeven_self_test

HOLD_BARS = 5
ARM_THRESHOLD = 1.0   # ATR multiple of favorable excursion needed before the trail arms (matches v22.420)
TRAIL_DISTANCES = [0.25, 0.5, 0.75, 1.0]  # ATR multiples, distance the trail stays behind the running peak


def build_trades_trailing(eff: pd.DataFrame, profile: pd.DataFrame, trail_dist: float | None):
    """trail_dist=None -> plain breakeven-once-armed (v22.420's own design,
    the reference point). trail_dist=X -> once armed at ARM_THRESHOLD, the
    stop continuously ratchets to (running_peak_high - X*ATR), never below
    breakeven and never loosening."""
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
                if trail_dist is None:
                    new_stop = entry_close  # breakeven, frozen once armed (v22.420 baseline)
                else:
                    new_stop = max(entry_close, peak_high - trail_dist * atr)
                stop = max(stop, new_stop)
        if exit_val is None:
            i = i0 + HOLD_BARS
            if i >= n_days:
                continue
            exit_val, exit_offset = closes[i], HOLD_BARS
        exit_date = dates[i0 + exit_offset]
        trades.append({
            "entry_date": bet["date_only"], "exit_date": exit_date,
            "hold_days": exit_offset, "was_stopped": exit_offset < HOLD_BARS,
            "gross_usd": (exit_val - entry_close) * POINT_VALUE_USD,
        })
    tdf = pd.DataFrame(trades)
    if len(tdf):
        tdf["exit_date"] = pd.to_datetime(tdf["exit_date"])
    return tdf


def _self_test():
    """Boundary case: a trade whose peak keeps climbing (120 -> 130) must
    have its stop keep climbing behind it once armed, at trail_dist below
    the RUNNING peak -- not frozen at breakeven, and never below breakeven.
    """
    entry, atr = 100.0, 10.0
    trail_dist = 0.5
    arm_threshold = 1.0
    day_highs = [112.0, 122.0, 132.0]  # MFE crosses 1.0x ATR (=10) on day 1 (112-100=12)
    day_lows = [108.0, 118.0, 128.0]
    stop = entry - 2 * atr
    peak = entry
    armed = False
    for k in range(3):
        assert day_lows[k] > stop, "should never be stopped in this monotonically-rising boundary case"
        peak = max(peak, day_highs[k])
        mfe = peak - entry
        if not armed and mfe >= arm_threshold * atr:
            armed = True
        if armed:
            new_stop = max(entry, peak - trail_dist * atr)
            stop = max(stop, new_stop)
    # After day 3, peak=132, trail stop should be 132 - 0.5*10 = 127, well above breakeven (100).
    assert abs(stop - 127.0) < 1e-9, f"expected trailing stop at 127.0 (peak-0.5*ATR), got {stop}"
    print("Self-test passed.")


def main():
    _breakeven_self_test()
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {SAMPLE_START} -> {SAMPLE_END} ...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)
    eff, profile = build_signals(profile)
    filter_pop = eff[~eff["is_high_vol"]].copy()
    print(f"FILTER (LOW-vol) population: {len(filter_pop)}\n")

    print("=" * 90)
    print("REFERENCE: breakeven-once-armed (v22.420's own adopted design)")
    print("=" * 90)
    ref = build_trades_trailing(filter_pop, profile, trail_dist=None)
    summarize("breakeven-once-armed", ref)

    print(f"\n{'='*90}")
    print("CONTINUOUS TRAILING STOP (arm @ 1.0x ATR, then trail X below the running peak)")
    print("=" * 90)
    for td in TRAIL_DISTANCES:
        tdf = build_trades_trailing(filter_pop, profile, trail_dist=td)
        summarize(f"trail @ {td}x ATR behind peak", tdf)

    print(f"\n{'='*90}\nMONTHLY CONSISTENCY (reference vs. the best-performing trail distance)\n{'='*90}")

    def monthly(label, d):
        if len(d) == 0:
            print(f"  {label}: no trades")
            return
        dd = d.copy()
        dd["ym"] = dd["exit_date"].dt.to_period("M")
        m = dd.groupby("ym")["gross_usd"].sum()
        pos, neg = (m > 0).sum(), (m < 0).sum()
        print(f"  {label}: {len(m)} months, {pos} pos ({100*pos/len(m):.1f}%), "
              f"{neg} losing ({100*neg/len(m):.1f}%), worst=${m.min():+,.2f}")

    monthly("breakeven-once-armed", ref)
    for td in TRAIL_DISTANCES:
        tdf = build_trades_trailing(filter_pop, profile, trail_dist=td)
        monthly(f"trail @ {td}x ATR", tdf)


if __name__ == "__main__":
    main()
