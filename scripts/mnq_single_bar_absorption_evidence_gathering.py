"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.259+)

Track B, refocused on genuinely fresh OHLC-native price-structure
mechanisms per owner redirect (2026-09-10). A single-bar-level
"absorption bar": a 1-minute bar with unusually HIGH volume (top-decile,
causal) AND unusually SMALL range (bottom-decile, causal) -- a
genuinely fresh, joint high-effort/low-result condition never tested at
this granularity. Distinct from the already-tested daily-level Amihud
illiquidity construction (v22.161, NULL, a ratio of |return|/dollar
-volume at DAILY resolution) and from the already-validated multi-day
range-persistence/clustering-ratio classifiers (which use trailing
statistics, not a single-bar joint condition).

Mechanism, named loser (Part II Sec II.6): a bar where heavy volume
produces almost no net price movement reflects a genuine, temporary
absorption of one-sided pressure by resting liquidity at the current
price -- plausibly a "coiled spring" that BREAKS OUT once the absorbing
side is exhausted (BREAKOUT account) vs. a bar reflecting simple
two-sided, balanced trading with no directional information at all (NULL
/no-effect account, tested by checking whether a subsequent break in
EITHER direction shows any asymmetric magnitude or timing).

Construction: RTH-only, pure OHLC+volume. Bar range and bar volume each
causally z-scored (as ratios) against a trailing 20-day distribution;
top-decile volume AND bottom-decile range jointly define the event;
forward return magnitude AND the sign of the FIRST subsequent bar to
close beyond the absorption bar's own range are used to test the
breakout account, direction-agnostic (no directional bias assumed for
the eventual break).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not
a pre-registered hypothesis, no variant budget consumed. Split-sample
discipline applied from the first run: dev 2020-2022, validation 2023
-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

VOLUME_DECILE = 0.67
RANGE_DECILE = 0.33
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rth["bar_range"] = rth["high"] - rth["low"]

    daily_avg_range = rth.groupby("trade_date")["bar_range"].mean()
    trailing_avg_range = daily_avg_range.rolling(20, min_periods=20).mean().shift(1)
    rth["trailing_avg_range"] = rth["trade_date"].map(trailing_avg_range)
    rth["range_ratio"] = rth["bar_range"] / rth["trailing_avg_range"]

    daily_avg_vol = rth.groupby("trade_date")["volume"].mean()
    trailing_avg_vol = daily_avg_vol.rolling(20, min_periods=20).mean().shift(1)
    rth["trailing_avg_vol"] = rth["trade_date"].map(trailing_avg_vol)
    rth["vol_ratio"] = rth["volume"] / rth["trailing_avg_vol"]
    return rth


def find_breakout_direction(rth: pd.DataFrame, events: pd.Index, max_lookahead: int = 30) -> pd.DataFrame:
    """For each event bar, find the sign of the first subsequent bar's own close
    that breaks beyond the event bar's own [low, high] range, within max_lookahead bars.

    CAUSALITY FIX (caught before trusting any result): the original version signed a
    forward return measured FROM THE ABSORPTION BAR by the eventual breakout direction --
    but that direction may only become knowable up to `max_lookahead` bars later, and a
    quick breakout mechanically implies price was already moving that direction during the
    absorption-bar-to-+15m window, making the original correlation near-tautological, not a
    genuine discovery. This version also returns the BREAKOUT BAR's own timestamp -- the
    earliest point at which the direction is causally known -- so the caller can measure
    forward returns starting from there instead."""
    idx = rth.index
    pos_map = {ts: i for i, ts in enumerate(idx)}
    highs, lows, closes = rth["high"].to_numpy(), rth["low"].to_numpy(), rth["close"].to_numpy()
    n = len(idx)
    rows = []
    for ts in events:
        i = pos_map[ts]
        ev_hi, ev_lo = highs[i], lows[i]
        direction = 0
        breakout_ts = None
        for j in range(i + 1, min(i + 1 + max_lookahead, n)):
            if closes[j] > ev_hi:
                direction = 1
                breakout_ts = idx[j]
                break
            if closes[j] < ev_lo:
                direction = -1
                breakout_ts = idx[j]
                break
        rows.append({"event_ts": ts, "direction": direction, "breakout_ts": breakout_ts})
    return pd.DataFrame(rows).set_index("event_ts")


def run_block(rth: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = rth[(rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())]
    block = block.dropna(subset=["range_ratio", "vol_ratio"])
    vol_thresh = block["vol_ratio"].quantile(VOLUME_DECILE)
    range_thresh = block["range_ratio"].quantile(RANGE_DECILE)
    events = block[(block["vol_ratio"] >= vol_thresh) & (block["range_ratio"] <= range_thresh)]
    print(f"  n single-bar absorption events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    breakout = find_breakout_direction(block, events.index)
    breakout = breakout[breakout["direction"] != 0].dropna(subset=["breakout_ts"])
    print(f"  n with a resolved breakout direction within 30 bars: {len(breakout):,} "
          f"({(breakout['direction']==1).sum():,} up, {(breakout['direction']==-1).sum():,} down)")

    # CAUSAL: forward return measured FROM the breakout bar itself (the earliest point the
    # direction is actually known), never from the absorption bar that preceded it.
    log_close = np.log(block["close"])
    breakout_pos = pd.Series(breakout["breakout_ts"].to_numpy(), index=breakout.index).map(
        lambda ts: block.index.get_loc(ts))
    for h in FORWARD_HORIZONS_MIN:
        signed_list = []
        for event_ts, row in breakout.iterrows():
            bpos = breakout_pos[event_ts]
            if bpos + h >= len(block):
                continue
            entry_close = log_close.iloc[bpos]
            exit_close = log_close.iloc[bpos + h]
            signed_list.append((exit_close - entry_close) * row["direction"])
        signed = signed_list
        if len(signed) < 20:
            continue
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUES post-breakout" if res.point_estimate > 0 else "REVERSES post-breakout"
        print(f"    {h}m (signed onto eventual breakout direction): n={len(signed):,}, "
              f"mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = build_signal(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests whether a single-bar absorption event (high volume, small range) followed by an")
    print("eventual directional break shows momentum continuation or reversal after that break.")


if __name__ == "__main__":
    main()
