"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.212+)
-- another genuinely new conditioning of MNQ_CAA1 (continuation-after
-absorption, formally registered Trial #1), using VPIN (order-flow
toxicity, v22.160, PROMISING/EXPLORATORY for magnitude) -- a variable
conceptually well-suited to this specific candidate (whose own mechanism
concerns whether heavy-volume level-tests reflect genuine, informed
participation or noise) and never before tried as a conditioning
dimension on MNQ_CAA1 (distinct from the already-tried clustering-ratio,
acceleration, and GEX-regime attempts, v22.19-21, all NULL).

Not a rescue attempt (Part I Sec 12) -- MNQ_CAA1 remains PROMISING/
EXPLORATORY regardless of this result.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: HIGH-VPIN account -- an absorption event occurring during
a period of elevated order-flow toxicity (heavily one-sided volume-
clock buckets) suggests the heavy volume behind the level test itself
reflects genuinely informed flow, strengthening the eventual
continuation. LOW-VPIN account (equally plausible) -- a calmer, more
balanced order-flow environment could instead make an absorption
event's own eventual resolution cleaner and more reliable, mirroring
the "calm precedes a clean signal" account behind the successful
overnight-range filter (v22.206).

Construction: reuses MNQ_CAA1's own identical, frozen event population
(`find_absorption_tests`) and VPIN's own identical volume-clock/BVC
construction (`build_volume_buckets`, `build_vpin`) both verbatim. Each
absorption event is matched, via a causal backward-looking as-of join
(no lookahead -- only VPIN values from buckets completed at or before
the event's own timestamp are used), to the most recently available
VPIN reading; events split into within-block VPIN terciles.

Budget-free Discovery-phase / Stage 2 conditioning work on an already
-registered Trial #1 -- NOT a new hypothesis, no variant budget
consumed (MNQ-OHLC ledger, 3/60 used). Split-sample discipline (Part I
Sec 10): dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_absorption_near_objective_level_evidence_gathering import HIGH_VOLUME_TERCILE, compute_vol_ratio, find_absorption_tests
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import build_prior_day_levels, to_rth
from mnq_vpin_toxicity_magnitude_evidence_gathering import build_vpin, build_volume_buckets

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def attach_vpin(events: pd.DataFrame, buckets: pd.DataFrame) -> pd.DataFrame:
    """Causal backward-looking as-of join: each event gets the VPIN value from the most
    recently COMPLETED bucket at or before its own timestamp -- no lookahead."""
    events_sorted = events.sort_index()
    buckets_valid = buckets.dropna(subset=["vpin"]).sort_index()
    merged = pd.merge_asof(
        events_sorted, buckets_valid[["vpin"]], left_index=True, right_index=True, direction="backward"
    )
    return merged


def run_group(rth_full: pd.DataFrame, events: pd.DataFrame, group_name: str):
    print(f"\n  {group_name}: n={len(events):,}")
    if len(events) < 30:
        print("    too few events, skipping")
        return
    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["test_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION confirmed" if res.point_estimate > 0 else "FADE"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def run_block(rth_full: pd.DataFrame, buckets: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    raw_block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    block = find_absorption_tests(raw_block, vol_thresh)
    events = block[block["test_dir"] != 0].copy()

    buckets_block = buckets[(buckets.index >= pd.Timestamp(start, tz="America/New_York")) &
                             (buckets.index <= pd.Timestamp(end, tz="America/New_York"))]
    events = attach_vpin(events, buckets_block).dropna(subset=["vpin"])

    threshold_lo = events["vpin"].quantile(1 / 3)
    threshold_hi = events["vpin"].quantile(2 / 3)
    high = events[events["vpin"] >= threshold_hi]
    low = events[events["vpin"] <= threshold_lo]
    run_group(rth_full, high, "HIGH VPIN (elevated order-flow toxicity)")
    run_group(rth_full, low, "LOW VPIN (balanced order flow)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    print("Building volume-clock VPIN buckets (this may take a moment)...")
    buckets = build_volume_buckets(rth)
    buckets = build_vpin(buckets)

    run_block(rth, buckets, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, buckets, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("A genuinely new conditioning of MNQ_CAA1 using VPIN order-flow toxicity -- conceptually")
    print("well-suited to this candidate's own informed-vs-noise absorption mechanism.")


if __name__ == "__main__":
    main()
