"""H_S trade-level performance stats on the CORRECTED (n=141) construction,
for both the naive and ATR stop designs -- extends
`hs_regenerate_monthly_performance.py`'s own monthly aggregation with the
whole-sample totals, win rate, worst trade, and losing-streak figures that
`strategies/H_S_value_area_breakdown_reversion/STRATEGY_DETAILS.md` §3
needs updated. Reuses the exact same construction and stop methodology as
that script and `phase8_hypothesis_s_atr_stop_comparison.py` -- no new
convention introduced. Diagnostic/maintenance, not logged against the
variant budget.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.phase8_hypothesis_s_atr_stop_comparison import wilder_atr, ATR_PERIOD, ATR_MULTIPLE, \
    STOP_BUFFER_POINTS, POINT_VALUE_USD
from scripts.phase8_hypothesis_s_full_correction_retest import MIN_GAP


def losing_streak(pnl: np.ndarray) -> int:
    streak, worst = 0, 0
    for p in pnl:
        if p <= 0:
            streak += 1
            worst = max(worst, streak)
        else:
            streak = 0
    return worst


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023 (corrected construction)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    profile = build_corrected_ohlc_profile(minute)

    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]
    closes, highs, lows = profile["close"].to_numpy(), profile["high"].to_numpy(), profile["low"].to_numpy()
    profile["fwd_ret_5d"] = np.r_[closes[5:] - closes[:-5], [np.nan] * 5]
    fwd_min_low = np.full(len(profile), np.nan)
    for i in range(len(profile) - 5):
        fwd_min_low[i] = lows[i + 1:i + 6].min()
    profile["fwd_min_low_5d"] = fwd_min_low
    profile["atr"] = wilder_atr(highs, lows, closes, ATR_PERIOD)

    raw = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw["row_idx"] = raw["date_only"].map(idx_by_date)
    sel, last = [], -np.inf
    for _, row in raw.iterrows():
        if row["row_idx"] - last >= MIN_GAP:
            sel.append(row)
            last = row["row_idx"]
    eff = pd.DataFrame(sel).reset_index(drop=True).dropna(subset=["fwd_ret_5d", "fwd_min_low_5d", "atr"])
    print(f"Effective bets (matches Hypothesis S's own n=141): {len(eff)}\n")

    eff["stop_naive"] = eff["low"] - STOP_BUFFER_POINTS
    eff["stop_atr"] = eff["close"] - ATR_MULTIPLE * eff["atr"]

    print(f"{'Design':<8}{'n':>5}{'win%':>8}{'stopped%':>10}{'worst':>10}{'total':>12}{'mean':>9}{'streak':>8}{'med.stop':>10}")
    for label, stop_col in [("naive", "stop_naive"), ("atr", "stop_atr")]:
        stop_level = eff[stop_col].to_numpy()
        stop_dist = eff["close"].to_numpy() - stop_level
        would_stop = eff["fwd_min_low_5d"].to_numpy() <= stop_level
        pnl = np.where(would_stop, -stop_dist, eff["fwd_ret_5d"].to_numpy())
        print(f"{label:<8}{len(pnl):>5}{100*(pnl>0).mean():>7.1f}%{100*would_stop.mean():>9.1f}%"
              f"{pnl.min():>10.2f}{pnl.sum():>12.2f}{pnl.mean():>9.2f}{losing_streak(pnl):>8}"
              f"{np.median(stop_dist):>10.2f}")
        print(f"    In USD (${POINT_VALUE_USD}/pt): total=${pnl.sum()*POINT_VALUE_USD:+,.2f}  "
              f"mean=${pnl.mean()*POINT_VALUE_USD:+,.2f}  worst=${pnl.min()*POINT_VALUE_USD:+,.2f}")

    print("\nComparison to STALE (pre-correction, n~169) figures previously in STRATEGY_DETAILS.md:")
    print("  naive: n=169, win=20.1%, stopped=79.3%, worst=-285.50, total=+4004.25, mean=+23.69")
    print("  atr:   n=169, win=61.5%, stopped=16.0%, worst=-768.62, total=+13331.53, mean=+78.88")


if __name__ == "__main__":
    main()
