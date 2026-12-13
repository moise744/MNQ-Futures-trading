"""XAU/USD track (RESEARCH_RULES.md v22.222+) -- the Initial-Balance failed
-breakout construction just tested on MNQ (v22.222, NULL), applied fresh
to XAU/USD's own NY session, no assumption of transfer (Part I Sec
2/22). Mirrors the already-tested XAU/USD Initial-Balance-BIAS screen
(v22.79, NULL) the same way the MNQ version mirrors v22.52 -- a genuine
breakout/failure event, not merely which side of the IB midpoint price
sat on.

Mechanism, named loser, identical framing to the MNQ screen:
FAILED-BREAKOUT-REVERSAL (a break of the IB that fails to hold within a
short window signals a trapped participant, driving a reversal for the
rest of the session) vs. CONTINUATION (a temporarily-failed break
reflects genuine, still-building pressure that eventually resumes).

Construction: NY-session-only. IB = first 60 minutes' own high/low
(matching the v22.79 screen's own convention); breakout = first
subsequent bar closing beyond the IB; failure = within 15 minutes, a
bar closes back inside the IB range; forward target = the remainder of
the NY session's own return, signed onto the negative of the original
breakout's own direction.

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

IB_END_MINUTES = 60
FAILURE_WINDOW_MIN = 15
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_failed_breakouts(ny: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_df in ny.groupby("trade_date"):
        day_df = day_df.sort_index()
        if len(day_df) < IB_END_MINUTES + 20:
            continue
        ib = day_df.iloc[:IB_END_MINUTES]
        rest = day_df.iloc[IB_END_MINUTES:]
        ib_hi, ib_lo = ib["high"].max(), ib["low"].min()

        breakout_idx = None
        breakout_dir = 0
        for i, (ts, row) in enumerate(rest.iterrows()):
            if row["close"] > ib_hi:
                breakout_idx, breakout_dir = i, 1
                break
            if row["close"] < ib_lo:
                breakout_idx, breakout_dir = i, -1
                break
        if breakout_idx is None:
            continue

        window = rest.iloc[breakout_idx + 1: breakout_idx + 1 + FAILURE_WINDOW_MIN]
        failure_idx = None
        for j, (ts, row) in enumerate(window.iterrows()):
            if ib_lo <= row["close"] <= ib_hi:
                failure_idx = j
                break
        if failure_idx is None:
            continue

        failure_row = window.iloc[failure_idx]
        day_close = day_df.iloc[-1]["close"]
        remainder_ret = np.log(day_close / failure_row["close"])
        rows.append({"trade_date": pd.Timestamp(d), "breakout_dir": breakout_dir,
                     "remainder_ret": remainder_ret})
    return pd.DataFrame(rows).set_index("trade_date").sort_index()


def run_block(events: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = events[(events.index >= pd.Timestamp(start)) & (events.index <= pd.Timestamp(end))]
    print(f"  n failed-breakout events: {len(block):,}")
    if len(block) < 20:
        print("  too few events, skipping")
        return
    signed = (block["remainder_ret"] * -block["breakout_dir"]).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "FAILED-BREAKOUT-REVERSAL (matches prediction)" if res.point_estimate > 0 else "CONTINUATION (contradicts prediction)"
    print(f"  remainder-of-session return signed onto reversal direction: mean={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    print("Finding Initial-Balance failed-breakout events...")
    events = find_failed_breakouts(ny)
    print(f"Total usable failed-breakout events (2020-2025): {len(events):,}")

    run_block(events, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(events, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Cross-instrument test of MNQ's own v22.222 finding, built fresh, not assumed to transfer.")


if __name__ == "__main__":
    main()
