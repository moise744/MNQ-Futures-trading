"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.333+)
-- Track B, pivoting from conditioning-variable attempts (both the
reference-level activity-regime recipe, v22.327-330, and Roll-spread
illiquidity conditioning, v22.331-333, now show weak, inconsistent
transfer as GENERAL levers) to a genuinely fresh BASE mechanism.

A "liquidity deterioration streak" -- a run of 3+ consecutive 1-minute
bars over which the intraday Roll (1984) implied illiquidity estimator
(already validated as a magnitude classifier, v22.290-291) is
MONOTONICALLY INCREASING -- combined with the concurrent price direction
over that same window, tested as a fresh, self-contained directional
candidate (not a conditioning cut of any existing one).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: EXHAUSTION account -- a sustained widening of the effective
bid-ask spread reflects deteriorating two-sided participation (liquidity
providers stepping back), often the terminal phase of a move before real
liquidity returns and the move reverses. CONTINUATION account -- a
sustained widening of the effective spread reflects informed flow
actively arriving while liquidity providers back away in response, a
genuine early-stage informational move that should continue once
providers re-price and step back in.

Construction: RTH-only, pure OHLC (no volume). Reuses the already-
validated intraday Roll-spread bar-level construction verbatim (20-bar
trailing rolling covariance of consecutive close-to-close price changes,
per-day, shifted by one bar -- no lookahead, fully known before the
current bar). A streak event fires the first time roll_spread has been
strictly increasing for STREAK_MIN=3 consecutive bars (a causal,
fires-at-first-qualifying-bar construction, matching the discipline
learned directly from MNQ_SMBR1's own confirmed retrospective-lookahead
flaw, v22.100 -- never requiring later confirmation); price direction =
sign(close[t] - close[t-STREAK_MIN]) over the identical window. Forward
return signed onto CONTINUATION (with price direction) and REVERSAL
(against it), both reported.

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
from mnq_swing_break_roll_spread_conditioning_evidence_gathering import add_roll_spread

STREAK_MIN = 3
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_streak_events(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rs = rth["roll_spread"].to_numpy()
    close = rth["close"].to_numpy()
    dates = rth["trade_date"].to_numpy()
    n = len(rth)

    fires = np.zeros(n, dtype=bool)
    price_dir = np.zeros(n, dtype=int)
    for i in range(STREAK_MIN, n):
        if dates[i] != dates[i - STREAK_MIN]:
            continue  # streak must be fully within a single RTH day
        window = rs[i - STREAK_MIN + 1:i + 1]
        prev = rs[i - STREAK_MIN:i]
        if np.any(np.isnan(window)) or np.any(np.isnan(prev)):
            continue
        # strictly increasing over the STREAK_MIN-bar window, ending at bar i,
        # and NOT already increasing one bar earlier (fires at the FIRST qualifying bar only)
        seq = rs[i - STREAK_MIN:i + 1]
        if np.any(np.isnan(seq)):
            continue
        is_increasing_now = np.all(np.diff(seq) > 0)
        if not is_increasing_now:
            continue
        if i - STREAK_MIN - 1 >= 0 and dates[i - STREAK_MIN - 1] == dates[i]:
            seq_prev = rs[i - STREAK_MIN - 1:i]
            if not np.any(np.isnan(seq_prev)) and np.all(np.diff(seq_prev) > 0):
                continue  # streak already qualified one bar earlier -- skip (already fired)
        fires[i] = True
        price_dir[i] = int(np.sign(close[i] - close[i - STREAK_MIN]))

    rth["streak_fire"] = fires
    rth["price_dir"] = price_dir
    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())].copy()
    events = block[block["streak_fire"] & (block["price_dir"] != 0)].copy()
    print(f"  n liquidity-deterioration-streak events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for label2, sign in [("CONTINUATION (with price direction)", 1), ("REVERSAL (against price direction)", -1)]:
        print(f"  -- {label2} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = (sub[col] * sub["price_dir"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building intraday Roll-spread series and liquidity-deterioration-streak events...")
    rth = add_roll_spread(rth)
    sig = find_streak_events(rth)
    n_events = int(sig["streak_fire"].sum())
    print(f"Total liquidity-deterioration-streak events (2020-2025): {n_events:,}")

    run_block(sig, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(sig, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("A genuinely fresh base mechanism -- a sustained liquidity-deterioration streak (Roll-spread")
    print("acceleration), never before tested as its own directional candidate in this program.")


if __name__ == "__main__":
    main()
