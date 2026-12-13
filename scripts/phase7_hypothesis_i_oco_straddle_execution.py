"""FX & XAU/USD track, Stage 2 (Strategy Engineering) -- Hypothesis I
signal/entry + execution-layer design: an OCO ("one cancels other")
straddle around FOMC SEP meetings.

Hypothesis I (`FXGOLD_USDJPY_PHASE5_HYPOTHESIS_I_RESULTS.md`) is a
MAGNITUDE-only raw edge (RESEARCH_RULES.md 0.2's EDGE layer): quarterly SEP
meetings produce a larger |2-day price reaction| on USD/JPY than
intermeeting decisions. It says NOTHING about direction. Per RESEARCH_RULES.md
0.2's sequencing rule, a raw edge like this needs its own SIGNAL/ENTRY and
EXECUTION layer research before it is anything more than a descriptive
fact -- since the edge is direction-agnostic, the natural execution
structure is a volatility-capture design, not a directional bet: an OCO
straddle (a buy-stop and a sell-stop placed symmetrically around a
reference price, whichever triggers first becomes the position, the other
is cancelled) is the standard real-world technique for monetizing a
"bigger move than usual, direction unknown" edge without needing an
options market (this project owns no FX options data).

Construction, fixed BEFORE seeing any result (RESEARCH_RULES.md 0.7):
  - Tested only on SEP meetings (where the edge says the larger move is
    concentrated) across Hypothesis I's own exact frozen dev (2008-2016)
    and validation (2017-2020) blocks and FOMC calendar/tier
    classification (RESEARCH_RULES.md 0.11 reuse) -- not a fresh hypothesis test,
    a Stage 2 execution-layer design exercise on an already-validated
    finding.
  - Reference price P0 = the last daily close strictly before the meeting
    date (identical "before" price Hypothesis I itself used).
  - Breakout width w = 0.5 * ATR20 (20-day trailing average daily true
    range, computed causally from data strictly before the meeting date)
    -- an economically motivated, non-fitted threshold: the move must
    exceed half a typical day's range to be worth the straddle's own cost,
    matching this project's own established convention of ATR-scaled,
    non-curve-fit thresholds (already used extensively elsewhere in this
    project, e.g. MNQ Hypothesis XXX).
  - Entry window: 1-minute bars from the start of the meeting day through
    the exit reference point below. Whichever of long_trigger=P0+w or
    short_trigger=P0-w is touched FIRST becomes the trade; if both are
    touched within the same 1-minute bar, the order can't be determined
    from OHLC alone -- the meeting is skipped (a disclosed, conservative
    convention, not favoring either direction).
  - Exit at the closing price of the first daily bar strictly after the
    meeting date (Hypothesis I's own "after" reference point) -- no
    separate stop-loss in this first-cut design.
  - Costs modeled via the corpus's own real bid/ask spread column
    (RESEARCH_RULES.md 0.3/0.4): a long entry crosses to the ask (bid+spread), a
    short entry crosses to the bid; the mirror on exit.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import sys

from engine.features.significance import block_bootstrap_mean
from engine.fx_corpus import load_range, resample

SYMBOL = sys.argv[1] if len(sys.argv) > 1 else "usdjpy"
FOMC_PATH = "data/external_macro/fomc_meeting_dates.csv"
SEP_MONTHS = {3, 6, 9, 12}
ATR_WINDOW = 20
BREAKOUT_MULT = 0.5

DEV_START, DEV_END = "2008-01-01", "2016-12-31"
VAL_START, VAL_END = "2017-01-01", "2020-12-31"
# Extension window added for Stage 2 sample-size extension (owner-directed, 2026-08-23): the FOMC calendar
# was already extended to 2026 by prior Discovery-phase work (Hypothesis J); 2021-2024 was never used by
# THIS execution design before (only by unrelated correlation-based hypotheses), so it is a legitimate,
# unmodified-construction extension, not a re-specification (RESEARCH_RULES.md 0.7). 2025-present remains this
# track's own reserved one-shot holdout (RESEARCH_RULES.md 0.8) and is deliberately NOT touched here.
EXT_START, EXT_END = "2021-01-01", "2024-12-31"


def load_daily_with_atr(load_start: str, load_end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, load_start, load_end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily["true_range"] = daily["high"] - daily["low"]
    daily["atr20"] = daily["true_range"].rolling(ATR_WINDOW, min_periods=ATR_WINDOW).mean().shift(1)
    return daily


def simulate_straddle(meeting_date: pd.Timestamp, daily: pd.DataFrame, minute: pd.DataFrame):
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

    window = minute[(minute["timestamp"] >= pd.Timestamp(meeting_date, tz="UTC")) &
                     (minute["timestamp"] < pd.Timestamp(exit_date, tz="UTC"))]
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
        entry_cost_price = fill_price + entry_spread  # buy crosses to the ask
        exit_price = exit_close  # sell at the bid (already the quoted close)
        net_ret = np.log(exit_price) - np.log(entry_cost_price)
    else:
        entry_cost_price = fill_price  # sell at the bid (already the quoted trigger)
        exit_price = exit_close + exit_spread  # buy back crosses to the ask
        net_ret = np.log(entry_cost_price) - np.log(exit_price)

    return {"meeting_date": meeting_date, "outcome": direction, "breakout_width": w,
            "fill_price": fill_price, "exit_price": exit_close, "net_ret": net_ret}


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
        r = simulate_straddle(d, daily, minute)
        if r is not None:
            results.append(r)

    df = pd.DataFrame(results)
    print(f"\n--- {label} ({start} to {end}) ---")
    print(f"  Total SEP meetings: {len(sep_meetings)}")
    print(f"  Simulated (data available): {len(df)}")
    for outcome in ["long", "short", "no_trigger", "ambiguous_skip"]:
        n = (df["outcome"] == outcome).sum() if len(df) else 0
        print(f"    {outcome}: {n}")

    traded = df[df["net_ret"].notna()]
    if len(traded) > 0:
        mean_ret = traded["net_ret"].mean()
        win_rate = (traded["net_ret"] > 0).mean()
        total_ret = traded["net_ret"].sum()
        print(f"  Traded meetings: n={len(traded)}, mean net log-return={mean_ret:+.5f} "
              f"({mean_ret*100:+.3f}%), win rate={win_rate:.1%}, total={total_ret:+.5f}")
    else:
        print("  No trades triggered in this block.")
    return df


def main():
    print(f"Stage 2 execution-layer design: OCO straddle around FOMC SEP meetings, {SYMBOL.upper()}")
    print(f"Breakout width = {BREAKOUT_MULT} x ATR({ATR_WINDOW}), spread-aware costs (bid/ask-crossing)")

    dev_df = run_block(DEV_START, DEV_END, "Development")
    val_df = run_block(VAL_START, VAL_END, "Validation")
    ext_df = run_block(EXT_START, EXT_END, "Extension (2021-2024, sample-size extension, not a re-test)")

    combined = pd.concat([dev_df, val_df, ext_df], ignore_index=True) if len(dev_df) or len(val_df) or len(ext_df) else pd.DataFrame()
    traded = combined[combined["net_ret"].notna()].sort_values("meeting_date") if len(combined) else pd.DataFrame()
    print("\n" + "=" * 78)
    print("COMBINED (dev + validation) -- significance check")
    print("=" * 78)
    if len(traded) > 0:
        mean_ret = traded["net_ret"].mean()
        win_rate = (traded["net_ret"] > 0).mean()
        print(f"  n={len(traded)}, mean net log-return={mean_ret:+.5f} ({mean_ret*100:+.3f}%), "
              f"win rate={win_rate:.1%}, total={traded['net_ret'].sum():+.5f}")
        res = block_bootstrap_mean(traded["net_ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
        print(f"  block_bootstrap_mean: point={res.point_estimate:+.5f}, "
              f"CI=[{res.ci_low:+.5f},{res.ci_high:+.5f}], p={res.p_value:.4f}")
        print(f"  Significant at alpha=0.05? {res.p_value < 0.05}")
    else:
        print("  No trades triggered.")


if __name__ == "__main__":
    main()
