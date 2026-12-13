"""OHLC-Based Technical Edge Discovery Program -- MNQ Phase A, seventh
screen: inside-bar breakout. A classic, well-defined candle-structure
setup (Part I Sec 5's own "candle structure" family) not yet tested this
session -- genuinely distinct from every prior screen: an inside bar is
defined purely relative to the SINGLE immediately preceding bar (its own
high < prior high AND its own low > prior low), not a rolling multi-bar
window (Phase A screen 4's own range-compression construction) or a
z-scored magnitude threshold (Phase A screen 1).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start; a year-by-year
replication check will be run before any promising dev/validation-
passing result is reported as encouraging.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.

Construction: bar[t] is an "inside bar" if high[t] < high[t-1] AND
low[t] > low[t-1] (its own entire range falls within the prior bar's
own range -- a single-bar contraction/indecision signature, no
lookahead since it only compares to the one bar immediately before).
The first subsequent bar whose own close breaks above the inside bar's
own high (up-break) or below its own low (down-break) defines the event
-- only the first break per inside-bar occurrence counts. Forward
5/10/15-minute return signed onto the break's own direction.

Mechanism, named loser (Part II Sec II.6): an inside bar represents a
single bar of contracted range/indecision immediately following a prior
bar -- a plausible, brief pause in order flow. BREAKOUT-CONTINUATION:
the eventual break resolves the indecision in the direction of renewed
participation, with range-bound/indecisive positions caught wrong-footed
the losing counterparty. BREAKOUT-FAILURE/FADE: an inside bar is too
short-lived (a single bar) to represent genuine consolidation, and any
break is noise that reverts, with breakout-chasers the losing
counterparty. Both tested, neither assumed.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
FORWARD_HORIZONS = [5, 10, 15]
BLOCK_SIZE = 30

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def build_signal(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["log_close"] = np.log(df["close"])

    is_inside = (df["high"] < df["high"].shift(1)) & (df["low"] > df["low"].shift(1))
    df["inside_high"] = df["high"].where(is_inside)
    df["inside_low"] = df["low"].where(is_inside)
    # The tracked inside-bar range persists forward (ffill) until a break resolves it -- each new
    # inside bar overwrites the tracked range with its own (the most recent inside bar governs).
    df["tracked_high"] = df["inside_high"].ffill()
    df["tracked_low"] = df["inside_low"].ffill()

    up_break_bar = df["close"] > df["tracked_high"]
    down_break_bar = df["close"] < df["tracked_low"]
    group_high = (df["tracked_high"] != df["tracked_high"].shift(1)).cumsum()
    group_low = (df["tracked_low"] != df["tracked_low"].shift(1)).cumsum()
    first_up_break = up_break_bar & (up_break_bar.astype(int).groupby(group_high).cumsum() == 1)
    first_down_break = down_break_bar & (down_break_bar.astype(int).groupby(group_low).cumsum() == 1)

    df["break_dir"] = 0
    df.loc[first_up_break & df["tracked_high"].notna(), "break_dir"] = 1
    df.loc[first_down_break & df["tracked_low"].notna(), "break_dir"] = -1

    for h in FORWARD_HORIZONS:
        fwd = df["log_close"].shift(-h) - df["log_close"]
        df[f"fwd_ret_signed_{h}m"] = fwd * df["break_dir"]
    return df


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    break_bars = df[df["break_dir"] != 0]
    print(f"\n  --- inside-bar breaks (up+down pooled, n={len(break_bars):,}) ---")
    for h in FORWARD_HORIZONS:
        sub = break_bars.dropna(subset=[f"fwd_ret_signed_{h}m"])
        ys = sub[f"fwd_ret_signed_{h}m"].to_numpy()
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "CONFIRMS break (continuation)" if res.point_estimate > 0 else "CONTRADICTS break (fade)"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f} [{interp}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    sig = build_signal(rth)
    n_up = (sig["break_dir"] == 1).sum()
    n_down = (sig["break_dir"] == -1).sum()
    print(f"Inside-bar up-breaks: {n_up:,}  down-breaks: {n_down:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Split-sample discipline (Part I Sec 10): a result is only described as encouraging if BOTH")
    print("development and validation show the same sign and clear significance at the same horizon --")
    print("checked year-by-year before being trusted, per this session's own relearned lesson.")


if __name__ == "__main__":
    main()
