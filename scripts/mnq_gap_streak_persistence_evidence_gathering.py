"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.220+)
-- continuing the fourth-independent-directional-edge search: a fresh
GAP-STREAK construction -- consecutive SAME-DIRECTION overnight gaps
(RTH open vs. the prior RTH close), genuinely distinct from both the
already-tested daily open-to-close streak (v19.2/v22.76-82, monotonic
-body reversal) and the single-gap-fill screen (v22.26/43/46). This asks
whether a RUN of gaps in the same direction (not full-session bars)
predicts the NEXT gap's own direction.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION account -- repeated same-direction overnight
gaps reflect a persistent, still-unfolding source of one-sided overnight
positioning (e.g. a sustained macro theme dominating thin overnight
liquidity), likely to produce another same-direction gap. EXHAUSTION
account -- a run of same-direction gaps consumes the available one-sided
overnight flow, making a reversal of the NEXT gap more likely as that
imbalance abates.

Construction: RTH-only, pure OHLC. gap = today's RTH open minus
yesterday's own RTH close (matching v22.26's own established
convention); a streak = 3+ consecutive same-signed gaps ending today;
forward target = the FOLLOWING day's own gap, signed onto the streak's
own direction.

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

MIN_STREAK = 3
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(rth_open=("open", "first"), rth_close=("close", "last"))
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()

    daily["prior_close"] = daily["rth_close"].shift(1)
    daily["gap"] = daily["rth_open"] - daily["prior_close"]
    daily["gap_sign"] = np.sign(daily["gap"])

    # causal running same-sign streak length ending at (and including) today
    signs = daily["gap_sign"].to_numpy()
    streak = np.zeros(len(signs))
    run = 0
    prev = 0.0
    for i, s in enumerate(signs):
        if s != 0 and s == prev:
            run += 1
        else:
            run = 1 if s != 0 else 0
        streak[i] = run
        prev = s
    daily["streak_len"] = streak

    daily["next_gap"] = daily["gap"].shift(-1)
    return daily.dropna(subset=["gap_sign", "next_gap"])


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    events = block[block["streak_len"] >= MIN_STREAK]
    print(f"  n streak-ending days (streak>={MIN_STREAK}): {len(events):,} (of {len(block):,} total days)")

    signed = (events["next_gap"] * events["gap_sign"]).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION (next gap same direction)" if res.point_estimate > 0 else "REVERSAL (next gap opposite direction)"
    print(f"  next-day gap signed onto streak direction: mean={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily gap-streak panel...")
    panel = build_daily_panel(rth)
    print(f"Total usable trading days (2020-2025): {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Consecutive same-direction overnight GAPS (not full-session bars) -- genuinely distinct")
    print("from the already-tested daily streak and single-gap-fill constructions.")


if __name__ == "__main__":
    main()
