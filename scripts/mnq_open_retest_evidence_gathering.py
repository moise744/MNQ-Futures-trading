"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.61+) --
a genuinely fresh candidate: the RTH day's own OPENING PRICE as a level
to be RETESTED later in the session. The opening price is a widely-
referenced intraday reference (many discretionary traders use "above/
below the open" as a standing directional bias filter), but has never
been tested in this program as a discrete level that price moves away
from and later returns to test -- every prior level test used the prior
day's high/low, the overnight high/low, a swing point, a round number,
or a volume-weighted level (POC) -- never today's OWN opening print
specifically revisited intraday.

Mechanism, named loser (Part II Sec II.6): a FAILED-RETEST-CONTINUES
account -- if price moves away from the open, then returns to retest it
and is rejected (fails to cross back through), that confirms the day's
own directional bias is intact, with counter-trend participants who
faded the original move away from the open the losing side once the
retest fails and the original move resumes. A RETEST-REVERSES account --
the open is a psychologically salient, widely-watched level (a common
discretionary bias marker); a genuine break back through it could
instead confirm the ORIGINAL move has fully exhausted, with trend-
following participants still positioned in the original direction now
the losing side as the day reverses.

Construction: RTH-only, pure OHLC. For each day, track the first
directional move away from the open (measured via the sign of price
relative to the open, once price has moved at least a small, disclosed
distance away -- 0.1% of the open price, to filter out immaterial noise
right at the open itself). The FIRST bar that returns to retest the
open (price crosses back to within a small tolerance of the open) after
that initial move defines the event. Two outcomes tested at that retest
point: does price CONTINUE through the open (confirming the retest
failed to hold, i.e. a genuine break) or REJECT (bounce away, confirming
the level held) -- forward return signed onto the ORIGINAL move's own
direction tests exactly this: a positive result = failed retest/
continuation of the original move; a negative result = retest succeeds/
reversal of the original move.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no additional variant budget consumed
(MNQ-OHLC ledger, 1/60 used). Split-sample discipline (Part I Sec 10)
applied from the first run: dev 2020-2022, validation 2023-2025.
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

MIN_MOVE_FRACTION = 0.001  # 0.1% of the open price, filters immaterial noise right at the open
RETEST_TOLERANCE_FRACTION = 0.0005  # 0.05% of the open price, "close enough" to count as a retest
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_open_retests(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    opens = rth.groupby("trade_date")["open"].transform("first")
    closes = rth["close"].to_numpy()
    opens_arr = opens.to_numpy()
    dates = rth["trade_date"].to_numpy()
    n = len(rth)

    event_dir = np.zeros(n, dtype=int)
    day_state = {}  # date -> "awaiting_move" | (direction, retest_pending) | "done"

    for i in range(n):
        d = dates[i]
        state = day_state.get(d, "awaiting_move")
        if state == "done":
            continue
        open_px = opens_arr[i]
        min_move = open_px * MIN_MOVE_FRACTION
        tol = open_px * RETEST_TOLERANCE_FRACTION

        if state == "awaiting_move":
            if closes[i] > open_px + min_move:
                day_state[d] = 1  # moved up first
            elif closes[i] < open_px - min_move:
                day_state[d] = -1  # moved down first
            continue

        direction = state  # +1 or -1: the original move's own direction
        # Waiting for a retest: price comes back within tolerance of the open.
        if abs(closes[i] - open_px) <= tol:
            event_dir[i] = direction
            day_state[d] = "done"

    rth["retest_dir"] = event_dir
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    events = block[block["retest_dir"] != 0].copy()
    print(f"  n open-retest events: {len(events):,} "
          f"({(events['retest_dir']==1).sum():,} up-then-retest, {(events['retest_dir']==-1).sum():,} down-then-retest)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["retest_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "FAILED RETEST (continues original move)" if res.point_estimate > 0 else "RETEST HOLDS (reverses original move)"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Detecting first move away from the open, then the first retest of it...")
    rth = find_open_retests(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the RTH day's own opening price as a level to be retested later in the session -- never")
    print("tried before (every prior level was prior-day/overnight/swing/round-number/POC, never today's")
    print("own open). Failed-retest-continues and retest-holds-reverses pre-registered as equally plausible.")


if __name__ == "__main__":
    main()
