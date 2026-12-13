"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.305+) --
Track B, OHLC-native microstructure search, continuing the pivot back to
genuine price-structure/microstructure combinations.

A fresh combination of two already-established classifiers: the
Roll-spread-spike direction screen (v22.302, MARGINAL -- real, majority
-sign-consistent reversion lean, pooled validation significance traced
substantially to one year) conditioned on the already-validated
activity-clustering-ratio classifier (v22.1, PROMISING/EXPLORATORY,
Question A/magnitude only, a Fano-factor-of-volume proxy for the book's
own near-critical-Hawkes account). Genuinely distinct from v22.302's own
plain pooled test and from the extreme-move x roll-spread-spike
conditioning (v22.305, a different base candidate) -- this asks whether
a liquidity-shock event (Roll-spread spike) is more informative when it
ALSO coincides with a bursty, self-exciting activity regime (book's own
"market-maker panic" account) than when it occurs during ordinary,
non-bursty conditions.

Mechanism, named loser (Part II Sec II.6), both tested equally:
HIGH-clustering (bursty/near-critical) spikes reflect a genuinely
self-reinforcing, forced-liquidation-style event -- favoring a STRONGER
reversion once the burst itself subsides -- vs. LOW-clustering (ordinary
/resilient) spikes, a more isolated, idiosyncratic liquidity blip with
less genuine informational content, favoring a WEAKER (or no) reversion.

Construction: reuses v22.302's own bug-fixed Roll-spread-spike
build_signal() verbatim for the spike event/direction; reuses v22.1's
own build_signal() verbatim for the causal clustering_ratio classifier,
joined on the shared RTH index. Spike events split into HIGH-clustering
vs. LOW-clustering (median split within each block, computed on the
spike-event population itself, not the full bar population) subsets.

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
from mnq_roll_spread_spike_direction_evidence_gathering import (
    build_signal as build_roll_signal, EXTREME_DECILE, BLOCK_SIZE, FORWARD_HORIZONS_MIN,
)
from mnq_activity_clustering_ratio_magnitude_evidence_gathering import build_signal as build_clustering_signal

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(rth: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = rth[(rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())]
    valid = block.dropna(subset=["spread_spike_z"])
    threshold = valid["spread_spike_z"].quantile(EXTREME_DECILE)
    events = valid[(valid["spread_spike_z"] >= threshold) & (valid["bar_dir"] != 0)].dropna(subset=["clustering_ratio"])

    med = events["clustering_ratio"].median()
    high_g = events[events["clustering_ratio"] >= med]
    low_g = events[events["clustering_ratio"] < med]
    print(f"  n spike events (with valid clustering_ratio): {len(events):,} "
          f"(HIGH-clustering n={len(high_g):,}, LOW-clustering n={len(low_g):,})")

    log_close = np.log(block["close"])
    for name, sub_g in [("HIGH-clustering", high_g), ("LOW-clustering", low_g)]:
        print(f"  -- {name} subset --")
        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h) - log_close
            sub_fwd = fwd.reindex(sub_g.index).dropna()
            e = sub_g.loc[sub_fwd.index]
            signed = sub_fwd * e["bar_dir"]
            if len(signed) < 30:
                print(f"    horizon={h}m: too few obs (n={len(signed)}), skipping")
                continue
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSION"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    roll_sig = build_roll_signal(rth)
    clustering_sig = build_clustering_signal(rth)
    rth["spread_spike_z"] = roll_sig["spread_spike_z"]
    rth["bar_dir"] = roll_sig["bar_dir"]
    rth["clustering_ratio"] = clustering_sig["clustering_ratio"].reindex(rth.index)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests whether the Roll-spread-spike's own directional lean (v22.302, MARGINAL) concentrates")
    print("in the HIGH-clustering (bursty) subset vs. the LOW-clustering (ordinary) subset.")


if __name__ == "__main__":
    main()
