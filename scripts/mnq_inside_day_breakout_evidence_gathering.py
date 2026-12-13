"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.267+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh, classical, named DAILY-resolution setup never explicitly
tested in this program: the "Inside Day" (a day whose own RTH range is
fully CONTAINED within the immediately preceding day's own range) and its
own following breakout direction. Distinct from every prior inside-bar
construction (v19.24, 1-minute-bar, single-preceding-bar containment,
NULL) and from NR7 (v22.83/84, "narrowest of 7," a different definition
of compression -- NR7 does not require containment, and an inside day
does not require being the narrowest of 7). Also distinct from the
already-tested Turtle Soup / Donchian-channel constructions (v22.151/152,
20-day rolling channel, NULL), which use a multi-week reference, not a
single prior day.

Mechanism, named loser (Part II Sec II.6): CONTINUATION account -- an
inside day reflects a session of unusually tight, indecisive trading
inside an already-established range; the following day's own directional
break of that tighter range reflects a genuine resolution of accumulated
pressure, favoring continuation, with traders fading the "obvious"
breakout the losing side (a classical Crabel-family account, same family
as NR7). REVERSAL account -- the breakout overextends on the inside
day's own thin, indecisive liquidity and reverts once that burst is
absorbed. Both tested with equal seriousness. Per the staleness gate
(Part II Sec II.7): the Inside Day is one of the most widely-taught
setups in retail/systematic technical-analysis literature (alongside
NR7) -- a strong prior expectation of a null or non-replicating result
applies, disclosed here before any result is seen.

Construction: RTH-only, pure OHLC, DAILY bars. Inside day = today's own
RTH high < prior day's own RTH high AND today's own RTH low > prior
day's own RTH low (strict containment). The FOLLOWING day's own first
1-minute bar closing beyond the inside day's own high/low defines a
breakout event; forward return from that bar signed onto breakout
direction, tested at 5/10/15/30/60-minute horizons.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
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

FORWARD_HORIZONS_MIN = [5, 10, 15, 30, 60]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_ranges(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(high=("high", "max"), low=("low", "min"))
    daily.index = pd.to_datetime(daily.index)
    prior_high = daily["high"].shift(1)
    prior_low = daily["low"].shift(1)
    daily["is_inside"] = (daily["high"] < prior_high) & (daily["low"] > prior_low)
    return daily.sort_index()


def build_breakout_events(rth: pd.DataFrame, daily: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    dates_sorted = daily.index.tolist()
    inside_level = {}
    for i in range(1, len(dates_sorted)):
        d = dates_sorted[i]
        prior = dates_sorted[i - 1]
        if bool(daily.loc[prior, "is_inside"]):
            inside_level[d.date()] = (daily.loc[prior, "high"], daily.loc[prior, "low"])

    rth["ins_hi"] = rth["trade_date"].map(lambda d: inside_level.get(d, (np.nan, np.nan))[0])
    rth["ins_lo"] = rth["trade_date"].map(lambda d: inside_level.get(d, (np.nan, np.nan))[1])

    closes = rth["close"].to_numpy()
    hi = rth["ins_hi"].to_numpy()
    lo = rth["ins_lo"].to_numpy()
    dates = rth["trade_date"].to_numpy()

    broke_up, broke_down = set(), set()
    direction = np.zeros(len(rth), dtype=int)
    for i in range(len(rth)):
        if np.isnan(hi[i]):
            continue
        d = dates[i]
        if closes[i] > hi[i] and d not in broke_up:
            direction[i] = 1
            broke_up.add(d)
        if closes[i] < lo[i] and d not in broke_down:
            direction[i] = -1
            broke_down.add(d)
    rth["break_dir"] = direction
    return rth


def run_block(rth_full: pd.DataFrame, daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block_daily = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    block_rth = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    marked = build_breakout_events(block_rth, block_daily)
    events = marked[marked["break_dir"] != 0].copy()
    print(f"  n inside-day-breakout events: {len(events):,} ({(events['break_dir']==1).sum():,} up, {(events['break_dir']==-1).sum():,} down)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(marked["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["break_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL/FADE"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily_ranges(rth)
    print(f"Total inside days flagged: {int(daily['is_inside'].sum()):,} / {len(daily):,} trading days")

    run_block(rth, daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the classical 'Inside Day' setup -- staleness-gate expectation disclosed up front")
    print("given decades of public familiarity with this exact named pattern.")


if __name__ == "__main__":
    main()
