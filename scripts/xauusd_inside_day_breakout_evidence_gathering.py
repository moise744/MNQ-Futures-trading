"""XAU/USD track (RESEARCH_RULES.md v22.268+) -- the same classical "Inside Day"
setup just tested on MNQ (v22.268, NULL -- a full sign flip between
blocks, both individually significant, opposite directions), never
tested on XAU/USD. Built and parameterized entirely fresh for this
instrument, per Part I Sec 2/22's own cross-asset-independence
requirement -- no assumption the MNQ result transfers.

Mechanism: identical to the MNQ version -- CONTINUATION account (an
inside day's own tight, contained range resolves via a following genuine
directional break) vs. REVERSAL account (the breakout overextends on
still-thin, indecisive liquidity). Staleness-gate expectation disclosed
up front.

Construction: NY-session-only, pure OHLC, daily bars. Inside day =
today's own NY-session high < prior day's own NY-session high AND
today's own NY-session low > prior day's own NY-session low (strict
containment). The following day's own first bar closing beyond the
inside day's own high/low defines a breakout event; forward return
signed onto direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

FORWARD_HORIZONS_MIN = [5, 10, 15, 30, 60]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_ranges(ny: pd.DataFrame) -> pd.DataFrame:
    daily = ny.groupby("trade_date").agg(high=("high", "max"), low=("low", "min"))
    daily.index = pd.to_datetime(daily.index)
    prior_high = daily["high"].shift(1)
    prior_low = daily["low"].shift(1)
    daily["is_inside"] = (daily["high"] < prior_high) & (daily["low"] > prior_low)
    return daily.sort_index()


def build_breakout_events(ny: pd.DataFrame, daily: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    dates_sorted = daily.index.tolist()
    inside_level = {}
    for i in range(1, len(dates_sorted)):
        d = dates_sorted[i]
        prior = dates_sorted[i - 1]
        if bool(daily.loc[prior, "is_inside"]):
            inside_level[d.date()] = (daily.loc[prior, "high"], daily.loc[prior, "low"])

    ny["ins_hi"] = ny["trade_date"].map(lambda d: inside_level.get(d, (np.nan, np.nan))[0])
    ny["ins_lo"] = ny["trade_date"].map(lambda d: inside_level.get(d, (np.nan, np.nan))[1])

    closes = ny["close"].to_numpy()
    hi = ny["ins_hi"].to_numpy()
    lo = ny["ins_lo"].to_numpy()
    dates = ny["trade_date"].to_numpy()

    broke_up, broke_down = set(), set()
    direction = np.zeros(len(ny), dtype=int)
    for i in range(len(ny)):
        if np.isnan(hi[i]):
            continue
        d = dates[i]
        if closes[i] > hi[i] and d not in broke_up:
            direction[i] = 1
            broke_up.add(d)
        if closes[i] < lo[i] and d not in broke_down:
            direction[i] = -1
            broke_down.add(d)
    ny["break_dir"] = direction
    return ny


def run_block(ny_full: pd.DataFrame, daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block_daily = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    block_ny = ny_full[(ny_full["trade_date"] >= pd.Timestamp(start).date()) & (ny_full["trade_date"] <= pd.Timestamp(end).date())]
    marked = build_breakout_events(block_ny, block_daily)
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
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    daily = build_daily_ranges(ny)
    print(f"Total inside days flagged: {int(daily['is_inside'].sum()):,} / {len(daily):,} trading days")

    run_block(ny, daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the classical 'Inside Day' setup on XAU/USD (MNQ v22.268, NULL) -- built independently.")


if __name__ == "__main__":
    main()
