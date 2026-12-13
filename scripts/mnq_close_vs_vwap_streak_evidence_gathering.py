"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.361+)
-- Track B, a nineteenth fresh BASE mechanism this segment: a 2-DAY
STREAK of the same close-vs-VWAP sign (already tested as a single-day
signal, v22.358, MARGINAL for REVERSION) -- does requiring the SAME
sign on BOTH of the two immediately preceding days sharpen the
already-documented single-day effect? Independently motivated (a
persistent 2-day imbalance should reflect a more established regime
than a single day, testable either direction), not a rescue of v22.358's
own already-classified result (Part I Sec 12) -- the single-day finding
stands unchanged regardless of this screen's own outcome.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness -- identical framing to v22.358: CONTINUATION account (a
persistent 2-day imbalance reflects genuine, still-unresolved pressure,
more likely to carry forward than a single day's own reading) vs.
REVERSION account (2 consecutive days closing away from their own VWAP
represents an even larger accumulated premium/discount, more likely to
mean-revert once absorbed).

Construction: RTH-only, OHLC+volume. Reuses the identical causal
within-day VWAP computation from v22.358 verbatim. Streak = the two
immediately preceding trading days both showing the SAME
close-vs-VWAP sign; forward return = today's own full RTH-session
return, signed onto that shared sign. Standard dev 2020-2022/
validation 2023-2025 split, block-bootstrap block_size=5.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). MNQ_CAA1/XAUUSD_ARLB1 entirely untouched.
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
from mnq_prior_close_vs_vwap_next_day_evidence_gathering import build_daily

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_streak(daily: pd.DataFrame) -> pd.DataFrame:
    daily = daily.copy()
    prev1 = daily["close_vs_vwap"].shift(1)
    prev2 = daily["close_vs_vwap"].shift(2)
    daily["streak_sign"] = np.where((prev1 == prev2) & (prev1 != 0), prev1, np.nan)
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    block = block.dropna(subset=["streak_sign", "session_ret"])
    print(f"  n days: {len(block):,}")
    if len(block) < 30:
        print("  too few obs, skipping")
        return

    for name, sign in [("CONTINUATION (matches the 2-day streak's own sign)", 1), ("REVERSION (against it)", -1)]:
        signed = (block["session_ret"] * block["streak_sign"] * sign).to_numpy()
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sigflag = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  -- {name} --  mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sigflag}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily close-vs-VWAP 2-day streak signal...")
    daily = build_daily(rth)
    daily = add_streak(daily)

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("A 2-day streak of the same close-vs-VWAP sign -- does requiring persistence sharpen")
    print("the already-documented single-day effect (v22.358, MARGINAL)?")


if __name__ == "__main__":
    main()
