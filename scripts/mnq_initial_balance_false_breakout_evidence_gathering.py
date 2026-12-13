"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.221+)
-- continuing the fourth-independent-directional-edge search: a FAILED
-BREAKOUT test at the Initial Balance (IB) boundary -- genuinely
distinct from both the already-tested Initial-Balance-BIAS screen
(v22.52, NULL, which used only which side of the IB midpoint price sat
on at minute 60, never examining an actual breakout/failure event) and
the already-tested opening-range breakout screen (v19.11, NULL, which
used the FIRST break of the opening range, without checking whether it
subsequently failed).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: FAILED-BREAKOUT-REVERSAL account -- a break of the IB
(first-60-minute range) that fails to hold and closes back inside
within a short window signals a trapped, now-losing breakout
participant, whose own unwinding drives a move for the REST of the
session opposite the failed breakout's own direction. CONTINUATION
account -- even a temporarily-failed break of the IB reflects genuine,
still-building directional pressure that eventually resumes in the
breakout's own original direction once the initial overextension
resolves.

Construction: RTH-only, pure OHLC. IB = first 60 RTH minutes' own
high/low (matching the v22.52 screen's own convention). A breakout
event = the first subsequent bar closing beyond the IB's own high or
low; FAILURE = within 15 minutes of that breakout bar, a bar closes
back inside the IB range. Forward target = the remainder of the
session's own return (from the failure bar's own close to 16:00 ET),
signed onto the NEGATIVE of the original breakout's own direction (the
failed-breakout-reversal account's own predicted direction).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025.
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

IB_END = "10:30"
FAILURE_WINDOW_MIN = 15
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_failed_breakouts(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rth["time"] = rth.index.time
    ib_end_t = pd.Timestamp(IB_END).time()

    rows = []
    for d, day_df in rth.groupby("trade_date"):
        day_df = day_df.sort_index()
        ib = day_df[day_df["time"] <= ib_end_t]
        rest = day_df[day_df["time"] > ib_end_t]
        if len(ib) < 30 or rest.empty:
            continue
        ib_hi, ib_lo = ib["high"].max(), ib["low"].min()

        # first breakout: first bar in `rest` whose close moves beyond the IB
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

        # failure: within FAILURE_WINDOW_MIN bars after the breakout, close back inside IB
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
                     "remainder_ret": remainder_ret, "failure_ts": failure_row.name})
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
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Finding Initial-Balance failed-breakout events...")
    events = find_failed_breakouts(rth)
    print(f"Total usable failed-breakout events (2020-2025): {len(events):,}")

    run_block(events, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(events, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Initial-Balance FAILED breakout (not merely which side of the IB midpoint price sat on),")
    print("genuinely distinct from the already-tested v22.52 IB-bias screen and v19.11 ORB screen.")


if __name__ == "__main__":
    main()
