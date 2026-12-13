"""A direct, independently-motivated follow-up on the hourly-mark
reversal candidate (v22.57, PROMISING/EXPLORATORY statistically, but
REJECTED as tradable because gross effect size, 0.27-1.18pt, sits below
the disclosed 1.5pt round-turn cost): does the reversal concentrate in,
and scale with, the SIZE of the hour-mark bar's own initiating move?

This is the same "small UNCONDITIONAL effect can still be a large,
tradeable CONDITIONAL effect" logic this program's own framework
explicitly calls for (RESEARCH_RULES.md Sec 6) -- not a post-hoc rescue: splitting
by the triggering event's own size, to test whether a more SELECTIVE
version of an already-established statistical pattern clears the cost
floor the unconditional version did not, is the same lever that worked
for MNQ_CAA1 and is applied here for a genuinely independent reason
(if the mechanism is a liquidity-driven "stop hunt" burst, a BIGGER burst
should plausibly produce a BIGGER, more mechanically-grounded reversal --
this is a substantive, falsifiable prediction, not a data-driven fishing
expedition after the fact).

Construction: identical hour-mark definition and forward-return
construction as v22.57. Hour-mark events split into terciles by the
ABSOLUTE size of the hour-mark bar's own body (|close-open|), computed
per block (no cross-block leakage). Tested at the 15-minute horizon (the
strongest pooled signal in the original screen) net of the same 1.5pt
disclosed round-turn cost, pooled 2020-2025 for power (this is a
stability/materiality characterization of an already-established pattern,
not a fresh dev/validation claim in its own right).

Budget-free Discovery-phase follow-up (RESEARCH_RULES.md Part II Sec II.12) -- no
additional variant budget consumed.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_hourly_mark_reversal_evidence_gathering import build_signal
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

HORIZON_MIN = 15
BLOCK_SIZE = 30
ASSUMED_ROUNDTURN_COST_POINTS = 1.5


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = build_signal(rth)
    closes = rth["close"]

    events = rth[rth["is_hour_mark"] & (rth["direction"] != 0)].copy()
    events["body_size"] = (events["close"] - events["open"]).abs()
    terciles = pd.qcut(events["body_size"], 3, labels=["small", "medium", "large"])
    print(f"n hour-mark events (pooled 2020-2025): {len(events):,}")
    print(f"body-size tercile boundaries (points): {events['body_size'].quantile([0.333, 0.667]).round(3).tolist()}")

    entry = closes.reindex(events.index)
    exit_ = closes.shift(-HORIZON_MIN).reindex(events.index)
    gross_pts = (exit_ - entry) * events["direction"]

    print(f"\n{'Tercile':>8} {'n':>8} {'gross_mean':>12} {'net_mean':>12} {'p-value':>10} {'Sig?':>6}")
    print("-" * 62)
    for tercile in ["small", "medium", "large"]:
        mask = terciles == tercile
        pts = gross_pts[mask].dropna()
        net = pts - ASSUMED_ROUNDTURN_COST_POINTS
        res = block_bootstrap_mean(net.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "YES" if res.p_value < 0.05 else "no"
        print(f"{tercile:>8} {len(net):>8,} {pts.mean():>+12.3f} {res.point_estimate:>+12.3f} {res.p_value:>10.4f} {sig:>6}")

    print(f"\n{'=' * 78}\nFollow-up conclusion (not a new formal trial; no variant budget consumed)")
    print("=" * 78)
    print("Tests whether the hour-mark reversal effect scales with the triggering bar's own size --")
    print("a substantive, falsifiable mechanistic prediction (bigger burst -> bigger reversal), not a")
    print("post-hoc search for a cost-surviving cut.")


if __name__ == "__main__":
    main()
