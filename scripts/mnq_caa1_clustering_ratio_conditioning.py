"""A fresh mechanism-inventory question, distinct from both prior uses of
the activity-clustering-ratio classifier (v22.1): does it discriminate
MNQ_CAA1's own continuation-after-absorption edge, specifically?

Genuinely different from v22.2 (NULL) and v22.5 (REJECTED), which both
paired the clustering-ratio classifier with the OVERNIGHT-LEVEL SWEEP
fade candidate (v21.6) -- a structurally unrelated mechanism. This
screen pairs it with MNQ_CAA1 for the first time, motivated by a
mechanism-specific story that did not apply to v21.6: MNQ_CAA1's own
event is fundamentally ABOUT volume (a heavy-volume level test that
fails to break), so whether that heavy volume occurs during an already
bursty/self-exciting activity regime (high clustering ratio, per the
book's own near-critical-Hawkes account) or during an otherwise placid
period is a more directly relevant distinction for THIS candidate than
it was for the overnight-sweep fade.

PRE-REGISTERED HYPOTHESIS, stated before any result is seen: the
continuation edge should be STRONGER in the HIGH clustering-ratio
tercile (the heavy-volume test occurs during an already bursty,
self-exciting activity regime, consistent with genuine ongoing
accumulation/distribution) than in the LOW tercile (the same heavy
volume occurs during an otherwise calm, regular period, more consistent
with a one-off, isolated absorption event). Both terciles reported in
full regardless of outcome (Part I Sec 12). Not a rescue of MNQ_CAA1,
which is already PROMISING/EXPLORATORY on its own unconditioned merits
-- this asks whether a further-refined subset carries a stronger edge,
exactly the same discipline already applied to v21.6.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_absorption_near_objective_level_evidence_gathering import (
    HIGH_VOLUME_TERCILE,
    compute_vol_ratio,
    find_absorption_tests,
)
from mnq_activity_clustering_ratio_magnitude_evidence_gathering import (
    CR_WINDOW_BARS,
    MIN_WINDOW_BARS,
)
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    to_rth,
)

HORIZON = 15
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_clustering_ratio(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    vol = rth["volume"]
    roll_mean = vol.rolling(CR_WINDOW_BARS, min_periods=MIN_WINDOW_BARS).mean().shift(1)
    roll_var = vol.rolling(CR_WINDOW_BARS, min_periods=MIN_WINDOW_BARS).var().shift(1)
    rth["clustering_ratio"] = roll_var / roll_mean
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    raw_block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    marked = find_absorption_tests(raw_block, vol_thresh)
    events = marked[marked["test_dir"] != 0].dropna(subset=["clustering_ratio"])
    print(f"  n events (with valid clustering_ratio): {len(events):,}")

    cr_terciles = pd.qcut(events["clustering_ratio"], 3, labels=["LOW", "MID", "HIGH"], duplicates="drop")
    log_close = np.log(rth_full["close"])
    fwd = log_close.shift(-HORIZON) - log_close

    for label_name in ["LOW", "MID", "HIGH"]:
        sub_idx = events.index[cr_terciles == label_name]
        sub_events = events.loc[sub_idx]
        sub_fwd = fwd.reindex(sub_idx).dropna()
        e = sub_events.loc[sub_fwd.index]
        signed = sub_fwd * e["test_dir"]  # continuation direction
        if len(signed) < 30:
            print(f"  {label_name}: too few events, skipping")
            continue
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {label_name} clustering-ratio tercile, n={len(signed):,}: "
              f"mean_signed_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)
    rth = add_clustering_ratio(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Pre-registered expectation: continuation edge stronger in HIGH clustering-ratio tercile than LOW.")
    print("Not a rescue of MNQ_CAA1 (already PROMISING/EXPLORATORY) -- asks whether a refined subset carries")
    print("a stronger edge, per Part I Sec 12.")


if __name__ == "__main__":
    main()
