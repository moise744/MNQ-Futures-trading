"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.82+) --
a genuinely fresh, classical, named technical setup never explicitly
tested in this program: NR7 ("Narrowest Range of 7," Toby Crabel's own
systematic-trading literature) -- a day whose own RTH range is the
narrowest of the trailing 7 trading days. Distinct from the already-
tested generic rolling-percentile range-compression screens (MNQ v19.4,
XAU/USD v20.15), which used a rolling PERCENTILE threshold rather than
this specific, well-known, exact "narrowest-of-7" definition.

Mechanism, named loser (Part II Sec II.6): Crabel's own account --
an NR7 day reflects a period of unusually tight consensus/low
volatility, and the FOLLOWING day's own directional break of the NR7
day's own range reflects a genuine resolution of that compressed
uncertainty, favoring CONTINUATION with traders who fade the "obvious"
breakout the losing side. Per the staleness gate (Part II Sec II.7):
this is a well-known, decades-old, heavily-publicized setup (popularized
in Crabel's own 1990 book, "Day Trading with Short Term Price Patterns
and Opening Range Breakout") -- a strong prior expectation of a null or
non-replicating result applies, disclosed here before any result is
seen. A REVERSAL account (the breakout overextends on the NR7 day's own
now-resolved but still-thin liquidity) is tested with equal seriousness.

Construction: RTH-only, pure OHLC, DAILY bars (Crabel's own original
formulation is daily-bar-based, not intraday). NR7 day = RTH range
(high-low) is the minimum of the trailing 7 trading days (inclusive).
The FOLLOWING day's own first bar closing beyond the NR7 day's own
high/low defines a breakout event; forward return from that bar signed
onto breakout direction, tested at 5/10/15/30/60-minute horizons.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
1/60 used). Split-sample discipline (Part I Sec 10) applied from the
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

NR_WINDOW = 7
FORWARD_HORIZONS_MIN = [5, 10, 15, 30, 60]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_ranges(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(high=("high", "max"), low=("low", "min"))
    daily.index = pd.to_datetime(daily.index)
    daily["range"] = daily["high"] - daily["low"]
    daily["is_nr7"] = daily["range"] == daily["range"].rolling(NR_WINDOW).min()
    return daily.sort_index()


def build_breakout_events(rth: pd.DataFrame, daily: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    dates_sorted = daily.index.tolist()
    nr7_level = {}
    for i in range(1, len(dates_sorted)):
        d = dates_sorted[i]
        prior = dates_sorted[i - 1]
        if daily.loc[prior, "is_nr7"]:
            nr7_level[d.date()] = (daily.loc[prior, "high"], daily.loc[prior, "low"])

    rth["nr7_hi"] = rth["trade_date"].map(lambda d: nr7_level.get(d, (np.nan, np.nan))[0])
    rth["nr7_lo"] = rth["trade_date"].map(lambda d: nr7_level.get(d, (np.nan, np.nan))[1])

    closes = rth["close"].to_numpy()
    hi = rth["nr7_hi"].to_numpy()
    lo = rth["nr7_lo"].to_numpy()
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
    print(f"  n NR7-breakout events: {len(events):,} ({(events['break_dir']==1).sum():,} up, {(events['break_dir']==-1).sum():,} down)")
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
    print(f"Total NR7 days flagged: {daily['is_nr7'].sum():,} / {len(daily):,} trading days")

    run_block(rth, daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests Toby Crabel's own classical NR7 setup -- staleness-gate expectation disclosed up front")
    print("given decades of public familiarity with this exact named pattern.")


if __name__ == "__main__":
    main()
