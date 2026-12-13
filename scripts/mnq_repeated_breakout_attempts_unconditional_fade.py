"""Immediate, genuinely causal follow-up on the repeated-breakout-attempts
screen (mnq_repeated_breakout_attempts_evidence_gathering.py): the
"forward return | SUCCESS" component of that screen is tautological by
construction (SUCCESS is defined as holding beyond the level for
ATTEMPT_HOLD_MIN=15 minutes, and the forward-return windows tested were
5/10/15m -- overlapping the very window used to define success), the
same forward-scan-confirmation trap already documented and fixed once
in this program (v22.260, feedback_forward_scan_confirmation_causality).

This script tests the genuinely causal, UNCONDITIONAL question instead:
at the exact onset bar of every attempt (attempt_num known immediately,
no forward information used), FADE the attempt's own breakout direction
(betting it fails and reclaims) and measure forward return over 5/10/15
/30 minutes -- WITHOUT conditioning on whether the attempt eventually
succeeds or fails. Given the already-established fact that 2nd+ attempts
fail 73-74% of the time (vs. ~46-49% for 1st attempts, near-identical
across both blocks), an unconditional fade bet at the 2nd+ attempt's own
onset is a fair, non-tautological test of whether that asymmetry
translates into a real forward-return edge.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels, to_rth,
)
from mnq_repeated_breakout_attempts_evidence_gathering import build_attempt_sequence

FORWARD_HORIZONS_MIN = [5, 10, 15, 30]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = df[(df.index.date >= pd.Timestamp(start).date()) & (df.index.date <= pd.Timestamp(end).date())]
    events = block[block["attempt_dir"] != 0].copy()
    bucket1 = events[events["attempt_num"] == 1]
    bucket2p = events[events["attempt_num"] >= 2]
    print(f"  n breakout attempts: {len(events):,} (1st={len(bucket1):,}, 2nd+={len(bucket2p):,})")

    for name, sub in [("1st attempt", bucket1), ("2nd+ attempt", bucket2p)]:
        print(f"  -- {name}, UNCONDITIONAL forward return, FADE bet (opposite the attempt's own direction) --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            s = sub.dropna(subset=[col]) if col in sub.columns else pd.DataFrame()
            if len(s) < 30:
                print(f"    horizon={h}m: too few obs (n={len(s)}), skipping")
                continue
            signed = s[col] * (-s["attempt_dir"])  # FADE direction = opposite the breakout attempt
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "FADE WINS" if res.point_estimate > 0 else "FADE LOSES (breakout continues)"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = build_attempt_sequence(rth)
    # extend forward-return horizons to include 30m (the base construction only computed 5/10/15m)
    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Genuinely causal, unconditional fade bet at the exact onset of each attempt -- no")
    print("conditioning on the eventual success/fail outcome, avoiding the tautology in the parent screen.")


if __name__ == "__main__":
    main()
