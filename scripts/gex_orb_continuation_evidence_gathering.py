"""Discovery-phase (RESEARCH_RULES.md 0.15/0.20), budget-free evidence-gathering,
step (a) of the new 0.25-point-7 translation methodology: does GEX's own
NEGATIVE/AMPLIFYING regime -- a genuine, mechanistically distinct claim
from VIX's own "more volatility" framing (dealers short gamma are
MECHANICALLY FORCED to trade WITH price direction, buying rallies and
selling declines, actively amplifying whichever way a move starts) --
condition an opening-range-breakout CONTINUATION signal better than
VIX's own already-tested, already-falsified magnitude filter (Hypothesis
GGGGG, decisively NOT SUPPORTED, p=0.9347)?

Reuses GGGGG's own exact signal/stop/hold construction (RESEARCH_RULES.md 0.11)
-- 15-minute opening range, 1-minute-bar breakout, 1.5x-ATR(20-minute)
stop, 30-minute hold -- changing ONLY the qualifying-day filter (GEX
regime instead of VIX magnitude).

DEV BLOCK ONLY (2020-2023). Not a hypothesis test; no variant-budget cost.
"""
from __future__ import annotations

import sys
from datetime import date, time

sys.path.insert(0, ".")

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
REF_MINUTES = 15
HOLD_MINUTES = 30
ATR_WINDOW = 20
ATR_MULT = 1.5
LAST_ENTRY_ET = time(15, 30)


def build_gex_median() -> tuple[pd.Series, float]:
    from scripts.phase5_hypothesis_rrrrrr_gex_forward_range import load_gex
    gex = load_gex()
    dev_gex = gex[(gex.index >= pd.Timestamp(DEV_START)) & (gex.index <= pd.Timestamp(DEV_END))]
    return gex, float(dev_gex.median())


def build_qualifying_dates(rth: pd.DataFrame, gex: pd.Series, gex_median: float, negative_regime: bool) -> set:
    """Day t qualifies if GEX's own most recent reading strictly before
    day t is in the specified regime (negative/amplifying if
    negative_regime=True, else positive/dampening)."""
    trading_dates = sorted(rth["trading_date"].unique())
    gex_dates_sorted = sorted(gex.index)
    qualifying = set()
    for d in trading_dates:
        d_ts = pd.Timestamp(d)
        prior = [gd for gd in gex_dates_sorted if gd < d_ts]
        if not prior:
            continue
        g = gex.loc[prior[-1]]
        if negative_regime and g < gex_median:
            qualifying.add(d)
        elif not negative_regime and g >= gex_median:
            qualifying.add(d)
    return qualifying


def build_signals(rth: pd.DataFrame, qualifying_dates: set) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        if d not in qualifying_dates:
            continue
        day_bars = day_bars.sort_values("ny_time").reset_index(drop=True) if "ny_time" in day_bars.columns else day_bars.reset_index(drop=True)
        n = len(day_bars)
        if n < REF_MINUTES + HOLD_MINUTES + 2:
            continue

        opens = day_bars["open"].to_numpy()
        closes = day_bars["close"].to_numpy()
        highs = day_bars["high"].to_numpy()
        lows = day_bars["low"].to_numpy()
        rng = (day_bars["high"] - day_bars["low"]).to_numpy()
        atr = pd.Series(rng).rolling(ATR_WINDOW).mean().to_numpy()

        ref_high = highs[:REF_MINUTES].max()
        ref_low = lows[:REF_MINUTES].min()

        if "ny_time" in day_bars.columns:
            last_entry_mask = day_bars["ny_time"] <= LAST_ENTRY_ET
            last_signal_idx = int(np.where(last_entry_mask)[0][-1]) if last_entry_mask.any() else n - 2
        else:
            last_signal_idx = min(359, n - 2)

        signal_i, direction = None, None
        search_start = max(REF_MINUTES, ATR_WINDOW)
        for i in range(search_start, min(last_signal_idx + 1, n - 1)):
            if closes[i] > ref_high:
                signal_i, direction = i, 1.0
                break
            if closes[i] < ref_low:
                signal_i, direction = i, -1.0
                break
        if signal_i is None:
            continue

        entry_i = signal_i + 1
        if entry_i >= n or np.isnan(atr[signal_i]) or atr[signal_i] <= 0:
            continue
        entry_price = opens[entry_i]
        stop_distance = ATR_MULT * atr[signal_i]
        stop_level = entry_price - stop_distance if direction > 0 else entry_price + stop_distance

        exit_price, exit_reason = None, None
        last_k = min(entry_i + HOLD_MINUTES, n) - 1
        for k in range(entry_i, last_k + 1):
            if direction > 0 and lows[k] <= stop_level:
                exit_price, exit_reason = stop_level, "stop"
                break
            if direction < 0 and highs[k] >= stop_level:
                exit_price, exit_reason = stop_level, "stop"
                break
        if exit_price is None:
            exit_price, exit_reason = closes[last_k], "time"

        trade_return = direction * (exit_price - entry_price)
        rows.append({"trading_date": d, "direction": direction, "trade_return": trade_return,
                     "exit_reason": exit_reason})
    return pd.DataFrame(rows)


def test_block(signals: pd.DataFrame, label: str):
    print(f"\n{label}: n={len(signals)}")
    if len(signals) < 5:
        print("  Too few trades.")
        return
    gate = block_bootstrap_mean(signals["trade_return"].tolist(), block_size=1, n_bootstrap=3000, seed=0)
    stop_rate = (signals["exit_reason"] == "stop").mean()
    print(f"  mean={gate.point_estimate:+.4f}pt  p={gate.p_value:.4f}  "
          f"CI=[{gate.ci_low:+.4f},{gate.ci_high:+.4f}]  stop_rate={stop_rate:.1%}")


def main():
    print("Loading MNQ 1-minute RTH bars, dev block (2020-2023) ...")
    rth = build_rth_bars(DEV_START, DEV_END)
    rth["trading_date"] = pd.to_datetime(rth["trading_date"])

    gex, gex_median = build_gex_median()
    print(f"GEX dev-block median (frozen, from RRRRRR's own convention): {gex_median:.2f}")

    for negative_regime, label in [(True, "NEGATIVE/AMPLIFYING GEX regime"), (False, "POSITIVE/DAMPENING GEX regime")]:
        qualifying = build_qualifying_dates(rth, gex, gex_median, negative_regime)
        print(f"\n{label}: {len(qualifying)} qualifying days")
        signals = build_signals(rth, qualifying)
        test_block(signals, f"ORB continuation, {label}")


if __name__ == "__main__":
    main()
