"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.304+) --
Track B, OHLC-native microstructure search, continuing the pivot back to
genuine price-structure/microstructure combinations (Part I Sec 16's own
MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION shape).

A genuinely fresh conditioning of the program's own very first Discovery
-phase base candidate (v19.1, extreme 5-minute-return-z-score reversal,
MARGINAL: real dev effect, fades in validation) -- using the newly-built
Roll-implied-spread SPIKE classifier (v22.302) as the conditioning
variable, not yet tried on this base candidate. Distinct from v22.3's
own trend-context conditioning (surprise vs. confirms-trend) and v19.14's
own volatility-LEVEL conditioning (both already tested on this identical
base candidate) -- this asks whether the extreme move's own accompanying
MICROSTRUCTURE STATE (illiquid/climactic vs. calm/orderly) discriminates
the reversal.

Pre-registered hypothesis, named loser (Part II Sec II.6), both tested
equally: SPIKE-ACCOMPANIED extreme moves (a Roll-spread spike coincides
with the extreme 5-minute move) reflect a genuinely climactic, illiquid,
forced-flow event -- late chasers are the structurally slow counterparty,
favoring a STRONGER reversal -- vs. NO-SPIKE extreme moves, which more
plausibly reflect a genuine, orderly, still-unfolding informational move
with normal liquidity, favoring a WEAKER reversal (or none).

Construction: reuses v19.1's own frozen to_rth/build_signal verbatim for
the base extreme-move signal; reuses v22.302's own bug-fixed Roll-spread
-spike z-score (trailing 500-bar, computed on the compact non-NaN
series) as the conditioning variable, joined on the shared RTH index.
Extreme-move bars split into SPIKE (top-decile spread_spike_z at the
extreme bar itself) vs. NO-SPIKE (below that threshold) subsets, each
tested against the identical forward-return targets.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered formal hypothesis, no variant budget consumed (MNQ-OHLC
ledger, 3/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from mnq_phaseA_extreme_move_reversal_evidence_gathering import (
    to_rth, build_signal, EXTREME_PERCENTILE, FORWARD_HORIZONS, BLOCK_SIZE,
    DEV_START, DEV_END, VAL_START, VAL_END,
)
from mnq_roll_spread_spike_direction_evidence_gathering import build_signal as build_roll_spike_signal

SPIKE_DECILE = 0.90


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    valid = df.dropna(subset=["ret_5m_z", "spread_spike_z"])
    hi = valid["ret_5m_z"].quantile(EXTREME_PERCENTILE)
    lo = valid["ret_5m_z"].quantile(1 - EXTREME_PERCENTILE)
    extreme = valid[(valid["ret_5m_z"] >= hi) | (valid["ret_5m_z"] <= lo)]

    spike_thresh = extreme["spread_spike_z"].quantile(SPIKE_DECILE)
    spike_g = extreme[extreme["spread_spike_z"] >= spike_thresh]
    nospike_g = extreme[extreme["spread_spike_z"] < spike_thresh]
    print(f"  n extreme-move bars: {len(extreme):,} (SPIKE subset n={len(spike_g):,}, NO-SPIKE subset n={len(nospike_g):,})")

    for name, sub_g in [("SPIKE", spike_g), ("NO-SPIKE", nospike_g)]:
        print(f"  -- {name} subset --")
        for h in FORWARD_HORIZONS:
            sub = sub_g.dropna(subset=[f"fwd_ret_{h}m"])
            if len(sub) < 30:
                print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
                continue
            xs = sub["ret_5m_z"].to_numpy()
            ys = sub[f"fwd_ret_{h}m"].to_numpy()
            res = block_bootstrap_correlation(xs.tolist(), ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            interp = "REVERSAL-leaning" if res.point_estimate < 0 else "CONTINUATION-leaning"
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(sub):,}, r={res.point_estimate:+.4f} [{interp}], p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    sig = build_signal(rth)
    roll_sig = build_roll_spike_signal(rth)
    sig["spread_spike_z"] = roll_sig["spread_spike_z"].reindex(sig.index)

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests whether the base extreme-move-reversal candidate's own edge (v19.1, MARGINAL)")
    print("concentrates in the SPIKE (climactic/illiquid) subset vs. the NO-SPIKE (calm/orderly) subset.")


if __name__ == "__main__":
    main()
