"""FX & XAU/USD track, Stage 2 (Strategy Engineering) -- Hypothesis I
execution design, SAME-DAY EXIT variant.

A genuinely different execution-layer question from the already-tested
"hold to next day's close" design (phase7_hypothesis_i_oco_straddle_execution.py,
n=191 pooled, p=0.0972 after extension) -- NOT a tune of that design's own
entry parameters (breakout width, reference price, cost model are all
IDENTICAL and unchanged). Per RESEARCH_RULES.md 0.2's own explicitly sanctioned
research question ("whether letting winners run (trailing) or taking a
fixed target performs better... tested head-to-head, not assumed"), this
tests the EXIT/holding-period design specifically: does capturing only the
SAME-DAY reaction (no overnight exposure) do better or worse than holding
into the next day's close?

Motivation, stated before any result was seen: this project's own
MNQ-track "POST_FOMC_DRIFT_EVIDENCE_GATHERING.md" (Discovery-phase, MNQ,
NOT directly transferable to FX per RESEARCH_RULES.md 0.12's non-transfer
principle -- cited here only as a reason to test this alternative, never
as evidence for what the FX result will be) found NO continuation after
large FOMC reactions on MNQ, if anything a lean toward MORE mean-reversion
in the largest-reaction subset. This motivates testing whether capturing
the immediate post-trigger move -- before any overnight/next-day
reversal risk -- improves on the original design, independent of whether
that MNQ-specific pattern actually holds on FX (untested here, and not
assumed).

Construction, identical to the original design except the exit:
  - Entry: unchanged (OCO straddle, breakout=0.5xATR20, same reference
    price, same ambiguous-skip rule).
  - Exit: the closing price of the SAME calendar day as the meeting
    (rather than the first daily close strictly AFTER the meeting date).
    No overnight exposure at all in this variant.
  - Costs: identical bid/ask-crossing convention.
Tested across Hypothesis I's own dev+validation+extension blocks
(2008-2024), the identical span already used for the original design --
2025-present remains this track's own reserved one-shot holdout,
untouched.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.fx_corpus import load_range, resample

SYMBOL = sys.argv[1] if len(sys.argv) > 1 else "usdjpy"
FOMC_PATH = "data/external_macro/fomc_meeting_dates.csv"
SEP_MONTHS = {3, 6, 9, 12}
ATR_WINDOW = 20
BREAKOUT_MULT = 0.5

DEV_START, DEV_END = "2008-01-01", "2016-12-31"
VAL_START, VAL_END = "2017-01-01", "2020-12-31"
EXT_START, EXT_END = "2021-01-01", "2024-12-31"


def load_daily_with_atr(load_start: str, load_end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, load_start, load_end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily["true_range"] = daily["high"] - daily["low"]
    daily["atr20"] = daily["true_range"].rolling(ATR_WINDOW, min_periods=ATR_WINDOW).mean().shift(1)
    return daily


def simulate_straddle_sameday(meeting_date: pd.Timestamp, daily: pd.DataFrame, minute: pd.DataFrame):
    before = daily[daily["date_only"] < meeting_date].tail(1)
    same_day = daily[daily["date_only"] == meeting_date]
    if len(before) == 0 or len(same_day) == 0:
        return None
    p0 = before["close"].iloc[0]
    atr20 = before["atr20"].iloc[0]
    if pd.isna(atr20) or atr20 <= 0:
        return None
    w = BREAKOUT_MULT * atr20
    long_trigger, short_trigger = p0 + w, p0 - w

    exit_close = same_day["close"].iloc[0]
    exit_spread = same_day["spread"].iloc[0] if "spread" in same_day.columns and not pd.isna(same_day["spread"].iloc[0]) else 0.0

    day_end = meeting_date + pd.Timedelta(days=1)
    window = minute[(minute["timestamp"] >= pd.Timestamp(meeting_date, tz="UTC")) &
                     (minute["timestamp"] < pd.Timestamp(day_end, tz="UTC"))]
    if len(window) == 0:
        return None

    direction, fill_price, entry_spread = None, None, 0.0
    for _, bar in window.iterrows():
        long_hit = bar["high"] >= long_trigger
        short_hit = bar["low"] <= short_trigger
        if long_hit and short_hit:
            return {"meeting_date": meeting_date, "outcome": "ambiguous_skip", "net_ret": None}
        if long_hit:
            direction, fill_price = "long", long_trigger
            entry_spread = bar["spread"] if "spread" in bar and not pd.isna(bar["spread"]) else 0.0
            break
        if short_hit:
            direction, fill_price = "short", short_trigger
            entry_spread = bar["spread"] if "spread" in bar and not pd.isna(bar["spread"]) else 0.0
            break

    if direction is None:
        return {"meeting_date": meeting_date, "outcome": "no_trigger", "net_ret": None}

    if direction == "long":
        entry_cost_price = fill_price + entry_spread
        exit_price = exit_close
        net_ret = np.log(exit_price) - np.log(entry_cost_price)
    else:
        entry_cost_price = fill_price
        exit_price = exit_close + exit_spread
        net_ret = np.log(entry_cost_price) - np.log(exit_price)

    return {"meeting_date": meeting_date, "outcome": direction, "net_ret": net_ret}


def run_block(start: str, end: str, label: str):
    fomc = pd.read_csv(FOMC_PATH)
    fomc["fomc_statement_date"] = pd.to_datetime(fomc["fomc_statement_date"])
    fomc = fomc[(fomc["fomc_statement_date"] >= start) & (fomc["fomc_statement_date"] <= end)].copy()
    fomc["month"] = fomc["fomc_statement_date"].dt.month
    sep_meetings = fomc[fomc["month"].isin(SEP_MONTHS)]["fomc_statement_date"].tolist()

    load_start = str(max(pd.to_datetime(start) - pd.Timedelta(days=60), pd.Timestamp("2008-01-01")))
    load_end = str(pd.to_datetime(end) + pd.Timedelta(days=7))
    minute = load_range(SYMBOL, load_start, load_end)
    daily = load_daily_with_atr(load_start, load_end)

    results = []
    for d in sep_meetings:
        r = simulate_straddle_sameday(d, daily, minute)
        if r is not None:
            results.append(r)

    df = pd.DataFrame(results)
    traded = df[df["net_ret"].notna()] if len(df) else pd.DataFrame()
    print(f"\n--- {label} ({start} to {end}) ---")
    print(f"  Total SEP meetings: {len(sep_meetings)}, simulated: {len(df)}, traded: {len(traded)}")
    if len(traded) > 0:
        print(f"  mean net log-return={traded['net_ret'].mean():+.5f}, "
              f"win rate={(traded['net_ret'] > 0).mean():.1%}")
    return traded


def main():
    print(f"Stage 2 execution-layer design, SAME-DAY EXIT variant: OCO straddle around FOMC SEP meetings, {SYMBOL.upper()}")
    print(f"Entry unchanged (breakout=0.5xATR20); exit = SAME calendar day close (no overnight exposure)")

    dev = run_block(DEV_START, DEV_END, "Development")
    val = run_block(VAL_START, VAL_END, "Validation")
    ext = run_block(EXT_START, EXT_END, "Extension (2021-2024)")

    combined = pd.concat([dev, val, ext], ignore_index=True)
    print("\n" + "=" * 78)
    print(f"{SYMBOL.upper()} COMBINED (2008-2024) -- significance check")
    print("=" * 78)
    if len(combined) > 0:
        mean_ret = combined["net_ret"].mean()
        win_rate = (combined["net_ret"] > 0).mean()
        print(f"  n={len(combined)}, mean net log-return={mean_ret:+.5f} ({mean_ret*100:+.3f}%), "
              f"win rate={win_rate:.1%}")
        res = block_bootstrap_mean(combined["net_ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
        print(f"  block_bootstrap_mean: point={res.point_estimate:+.5f}, "
              f"CI=[{res.ci_low:+.5f},{res.ci_high:+.5f}], p={res.p_value:.4f}")
        print(f"  Significant at alpha=0.05? {res.p_value < 0.05}")
    else:
        print("  No trades.")
    return combined


if __name__ == "__main__":
    main()
