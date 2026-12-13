"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.233+)
-- Track B (owner-directed 2026-09-08): resume genuinely NEW edge
discovery, independent of the now-frozen MNQ_CAA1 (absorption-at-a
-level continuation) and XAUUSD_ARLB1 (session-transition fade)
mechanisms. First candidate: SUSTAINED close-location-value (CLV)
persistence -- genuinely distinct from every prior streak construction
this program has tried, which counted consecutive SAME-DIRECTION bars
(sign of close-open) or monotonic BODY SIZE (MNQ_SMBR1, now BLOCKED for
a confirmed retrospective-lookahead flaw, v22.100). CLV instead measures
WHERE within its own high-low range each bar closed -- a genuinely
different feature (positional strength of each bar's own close, not
direction or body size), and is PURE PRICE/RANGE (no volume at all),
making it directly, fairly testable on XAU/USD too without violating
Track B's own no-centralized-volume constraint for that instrument.

Causality, learned directly from the MNQ_SMBR1 lesson: this construction
fires at the FIRST bar where a run of N consecutive one-sided-CLV bars
can already be observed (the Nth bar itself, using only that bar and the
N-1 before it) -- never requiring knowledge of what the NEXT bar does,
which is exactly the retrospective trap that got MNQ_SMBR1 blocked.

Mechanism, named loser (Part II Sec II.6), both directions tested with
equal seriousness: PERSISTENCE account -- N consecutive bars closing
strongly toward one extreme of their own range reflects sustained,
one-sided aggressive order flow (buyers/sellers repeatedly lifting
offers/hitting bids near the top/bottom of each bar's own range), likely
to continue for at least a few more minutes as that flow persists;
counter-trend fade traders stepping in front of it are the structurally
wrong-footed counterparty. EXHAUSTION account -- a sustained one-sided
run consumes the readily-available liquidity/interest in that direction,
making a reversal more likely once it ends.

Construction: RTH-only, pure OHLC (no volume). CLV(bar) =
((close-low)-(high-close))/(high-low), bounded [-1,1]. A run qualifies
at bar i if bars [i-N+1, i] all have CLV >= +0.3 (bullish run) or all
<= -0.3 (bearish run). Forward return at 5/10/15/30 minutes signed onto
the run's own direction.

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

N_BARS = 5
CLV_THRESHOLD = 0.3
FORWARD_HORIZONS_MIN = [5, 10, 15, 30]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rng = rth["high"] - rth["low"]
    clv = np.where(rng > 0, ((rth["close"] - rth["low"]) - (rth["high"] - rth["close"])) / rng, 0.0)
    rth["clv"] = clv

    is_bull = rth["clv"] >= CLV_THRESHOLD
    is_bear = rth["clv"] <= -CLV_THRESHOLD
    # causal: qualifies at bar i using only bars i-N+1..i (already observed)
    bull_run = is_bull.rolling(N_BARS).sum() == N_BARS
    bear_run = is_bear.rolling(N_BARS).sum() == N_BARS

    rth["direction"] = 0
    rth.loc[bull_run, "direction"] = 1
    rth.loc[bear_run, "direction"] = -1
    return rth


def run_block(rth: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = rth[(rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())]
    events = block[block["direction"] != 0]
    print(f"  n events: {len(events):,} ({(events['direction']==1).sum():,} bull runs, {(events['direction']==-1).sum():,} bear runs)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(block["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["direction"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "PERSISTENCE" if res.point_estimate > 0 else "EXHAUSTION"
        print(f"    horizon={h:>2}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = build_signal(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Sustained CLV persistence -- genuinely new momentum-persistence mechanism, independent of")
    print("both frozen candidates. Pure price/range, no volume -- fairly testable on XAU/USD too.")


if __name__ == "__main__":
    main()
