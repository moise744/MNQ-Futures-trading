"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.264+)

Track B, refocused on genuinely fresh OHLC-native price-structure
mechanisms per owner redirect (2026-09-10). A within-day session
-transition construction, applying `XAUUSD_ARLB1`'s own successful
mechanism shape (a range set during one window, swept during a LATER,
distinct window) to MNQ's own RTH session structure: does the FINAL
hour of RTH (15:00-16:00 ET) test/sweep the range set during the FIRST
hour (09:30-10:30 ET)? Genuinely distinct from the Initial Balance bias
screen (v22.52, NULL, tests midpoint SIDE, not a sweep/fade of the range
itself) and from the opening-range breakout screen (v19.11, NULL, tests
breaks occurring at ANY point during the day, not specifically the
session's own final hour).

Mechanism, named loser (Part II Sec II.6): FADE (the session's own
final-hour liquidity, thinning as institutional participants wind down
for the day, sweeps stops resting just beyond the morning's own range
before any genuine follow-through) vs. CONTINUATION (a genuine break of
the morning's own range late in the day reflects a real net directional
resolution for the session, continuing into the close).

Construction: RTH-only, pure OHLC. Opening-hour range = 09:30-10:30 ET
high/low; event = the first bar in the 15:00-16:00 ET window whose own
close breaks that range; forward return measured to the RTH close (a
natural, session-bounded horizon, distinct from every fixed 5/10/15
-minute horizon used elsewhere -- since the event itself occurs in the
session's own final hour, only session-close is a meaningful target).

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

OPEN_START, OPEN_END = "09:30", "10:30"
CLOSE_WINDOW_START, CLOSE_WINDOW_END = "15:00", "16:00"
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_events(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    t = rth.index.time

    open_mask = (t >= pd.Timestamp(OPEN_START).time()) & (t < pd.Timestamp(OPEN_END).time())
    opening = rth[open_mask]
    open_hi = opening.groupby("trade_date")["high"].max()
    open_lo = opening.groupby("trade_date")["low"].min()

    close_mask = (t >= pd.Timestamp(CLOSE_WINDOW_START).time()) & (t < pd.Timestamp(CLOSE_WINDOW_END).time())
    closing = rth[close_mask].copy()
    closing["ref_hi"] = closing["trade_date"].map(open_hi)
    closing["ref_lo"] = closing["trade_date"].map(open_lo)

    closes = closing["close"].to_numpy()
    rhi, rlo = closing["ref_hi"].to_numpy(), closing["ref_lo"].to_numpy()
    dates = closing["trade_date"].to_numpy()

    broke_up_today, broke_down_today = set(), set()
    direction = np.zeros(len(closing), dtype=int)
    for i in range(len(closing)):
        if np.isnan(rhi[i]):
            continue
        d = dates[i]
        if closes[i] > rhi[i] and d not in broke_up_today:
            direction[i] = 1
            broke_up_today.add(d)
        if closes[i] < rlo[i] and d not in broke_down_today:
            direction[i] = -1
            broke_down_today.add(d)
    closing["break_dir"] = direction

    session_close = rth.groupby("trade_date")["close"].last()
    closing["session_close"] = closing["trade_date"].map(session_close)
    closing["fwd_ret_to_close"] = np.log(closing["session_close"]) - np.log(closing["close"])
    return closing


def run_block(rth: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = rth[(rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())]
    marked = find_events(block)
    events = marked[marked["break_dir"] != 0].dropna(subset=["fwd_ret_to_close"])
    print(f"  n opening-hour-range break events (in closing hour): {len(events):,} "
          f"({(events['break_dir']==1).sum():,} up, {(events['break_dir']==-1).sum():,} down)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for hyp_name, direction_multiplier in [("FADE", -1), ("CONTINUATION", +1)]:
        signed = (events["fwd_ret_to_close"] * events["break_dir"] * direction_multiplier).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    [{hyp_name:>12}] to session close: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests whether the RTH session's own final hour tests/sweeps the range set during the")
    print("opening hour -- a within-day analogue of XAUUSD_ARLB1's own session-transition fade.")


if __name__ == "__main__":
    main()
