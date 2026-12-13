"""FX & XAU/USD track, Stage 2 (Strategy Engineering) -- Hypothesis I
execution design, WITH EXPLICIT STOP-LOSS variant.

A third, materially different execution-layer addition to the OCO
straddle (neither entry parameters nor exit timing are changed from
Variant A's own already-tested "hold to next day's close" design --
phase7_hypothesis_i_oco_straddle_execution.py, pooled n=191, p=0.0972).
Both Variant A and Variant B (same-day exit) had NO stop-loss at all on
the open position, a disclosed gap named explicitly in
FXGOLD_PHASE7_HYPOTHESIS_I_OCO_STRADDLE_EXECUTION.md as a legitimate
future step.

Per RESEARCH_RULES.md 0.2's own principle -- "its natural invalidation condition
... derived from the mechanism itself" -- this variant adds a symmetric,
mechanism-consistent stop-loss: since the straddle's own thesis is "a
bigger move than usual is coming, direction unknown," a clean invalidation
signal is price round-tripping all the way through the ORIGINAL straddle's
own opposite trigger level. If a long position (entered at P0+w) later
sees price fall back to P0-w (the short trigger, a distance of 2w away)
before the scheduled exit, the "big move" thesis has been directly
contradicted (price didn't just fail to continue, it reversed the entire
width of the setup) -- exit early at that level instead of holding to the
scheduled close. This is a fixed, non-tuned distance derived directly from
the entry construction itself, not a new free parameter chosen to
optimize this test's own result (RESEARCH_RULES.md 0.7).

Base design: Variant A's own next-day-close exit (chosen over Variant B's
same-day exit since A has the larger economic magnitude and is the more
natural base to add risk management to). Entry, breakout width, reference
price, and cost model are all unchanged.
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


def simulate_straddle_with_stop(meeting_date: pd.Timestamp, daily: pd.DataFrame, minute: pd.DataFrame):
    before = daily[daily["date_only"] < meeting_date].tail(1)
    after = daily[daily["date_only"] > meeting_date].head(1)
    if len(before) == 0 or len(after) == 0:
        return None
    p0 = before["close"].iloc[0]
    atr20 = before["atr20"].iloc[0]
    if pd.isna(atr20) or atr20 <= 0:
        return None
    w = BREAKOUT_MULT * atr20
    long_trigger, short_trigger = p0 + w, p0 - w

    exit_date = after["date_only"].iloc[0]
    exit_close = after["close"].iloc[0]
    exit_spread = after["spread"].iloc[0] if "spread" in after.columns and not pd.isna(after["spread"].iloc[0]) else 0.0

    full_window = minute[(minute["timestamp"] >= pd.Timestamp(meeting_date, tz="UTC")) &
                          (minute["timestamp"] < pd.Timestamp(exit_date, tz="UTC"))]
    if len(full_window) == 0:
        return None

    # Phase 1: find the entry trigger.
    direction, fill_price, entry_spread, entry_idx = None, None, 0.0, None
    for idx, bar in full_window.iterrows():
        long_hit = bar["high"] >= long_trigger
        short_hit = bar["low"] <= short_trigger
        if long_hit and short_hit:
            return {"meeting_date": meeting_date, "outcome": "ambiguous_skip", "net_ret": None}
        if long_hit:
            direction, fill_price, entry_idx = "long", long_trigger, idx
            entry_spread = bar["spread"] if "spread" in bar and not pd.isna(bar["spread"]) else 0.0
            break
        if short_hit:
            direction, fill_price, entry_idx = "short", short_trigger, idx
            entry_spread = bar["spread"] if "spread" in bar and not pd.isna(bar["spread"]) else 0.0
            break

    if direction is None:
        return {"meeting_date": meeting_date, "outcome": "no_trigger", "net_ret": None}

    # Phase 2: from the entry bar onward, check whether the OPPOSITE trigger is hit
    # (the symmetric, mechanism-derived stop-loss) before the scheduled exit.
    stop_level = short_trigger if direction == "long" else long_trigger
    post_entry = full_window.loc[entry_idx:]
    stopped_out, stop_spread = False, 0.0
    for _, bar in post_entry.iloc[1:].iterrows():  # skip the entry bar itself
        if direction == "long" and bar["low"] <= stop_level:
            stopped_out = True
            stop_spread = bar["spread"] if "spread" in bar and not pd.isna(bar["spread"]) else 0.0
            break
        if direction == "short" and bar["high"] >= stop_level:
            stopped_out = True
            stop_spread = bar["spread"] if "spread" in bar and not pd.isna(bar["spread"]) else 0.0
            break

    if stopped_out:
        exit_price_raw = stop_level
        exit_spread_used = stop_spread
        outcome_tag = f"{direction}_stopped"
    else:
        exit_price_raw = exit_close
        exit_spread_used = exit_spread
        outcome_tag = direction

    if direction == "long":
        entry_cost_price = fill_price + entry_spread
        exit_price = exit_price_raw  # sell at the bid
        net_ret = np.log(exit_price) - np.log(entry_cost_price)
    else:
        entry_cost_price = fill_price
        exit_price = exit_price_raw + exit_spread_used  # buy back crosses to the ask
        net_ret = np.log(entry_cost_price) - np.log(exit_price)

    return {"meeting_date": meeting_date, "outcome": outcome_tag, "net_ret": net_ret}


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
        r = simulate_straddle_with_stop(d, daily, minute)
        if r is not None:
            results.append(r)

    df = pd.DataFrame(results)
    traded = df[df["net_ret"].notna()] if len(df) else pd.DataFrame()
    print(f"\n--- {label} ({start} to {end}) ---")
    print(f"  Total SEP meetings: {len(sep_meetings)}, simulated: {len(df)}, traded: {len(traded)}")
    if len(traded) > 0:
        n_stopped = traded["outcome"].str.endswith("_stopped").sum()
        print(f"  Stopped out early: {n_stopped}/{len(traded)}")
        print(f"  mean net log-return={traded['net_ret'].mean():+.5f}, "
              f"win rate={(traded['net_ret'] > 0).mean():.1%}")
    return traded


def main():
    print(f"Stage 2 execution-layer design, WITH SYMMETRIC STOP-LOSS: OCO straddle around FOMC SEP meetings, {SYMBOL.upper()}")
    print("Entry/exit-timing unchanged from Variant A; stop-loss added at the opposite (unused) trigger level")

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
        n_stopped = combined["outcome"].str.endswith("_stopped").sum()
        print(f"  n={len(combined)}, stopped early={n_stopped}, mean net log-return={mean_ret:+.5f} "
              f"({mean_ret*100:+.3f}%), win rate={win_rate:.1%}")
        res = block_bootstrap_mean(combined["net_ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
        print(f"  block_bootstrap_mean: point={res.point_estimate:+.5f}, "
              f"CI=[{res.ci_low:+.5f},{res.ci_high:+.5f}], p={res.p_value:.4f}")
        print(f"  Significant at alpha=0.05? {res.p_value < 0.05}")
    else:
        print("  No trades.")
    return combined


if __name__ == "__main__":
    main()
