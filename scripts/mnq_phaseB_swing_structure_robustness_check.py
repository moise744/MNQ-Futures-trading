"""OHLC-Based Technical Edge Discovery Program -- robustness/parameter-
perturbation check for the MNQ Phase B swing-structure-break candidate
(see MNQ_OHLC_PHASEB_SWING_STRUCTURE_BREAK_EVIDENCE_GATHERING.md).

This is NOT a search for a better-looking parameter -- K=3 already passed
both gates at 5m/10m. Per Part I Sec 11 and Part II Sec II.7's own
threshold-artifact-risk check, this asks whether the ALREADY-FOUND
reclaim/fade effect is a genuinely stable regional phenomenon (present
across nearby K values) or an artifact specific to one exact parameter
choice. Pre-specified before running: test K=2 and K=5 (one step down,
one step up from the original K=3), report the 5m and 10m results (the
two horizons that passed both gates at K=3) for both dev and validation,
unmodified otherwise from the original construction.

Budget-free Discovery-phase work (RESEARCH_RULES.md Part II Sec II.12) -- no
variant budget consumed.
"""
from __future__ import annotations

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.mnq_phaseB_swing_structure_break_evidence_gathering import (
    BLOCK_SIZE,
    DEV_END,
    DEV_START,
    VAL_END,
    VAL_START,
    build_signal,
    to_rth,
)

ROBUSTNESS_K_VALUES = [2, 5]
CHECK_HORIZONS = [5, 10]


def run_block(df: pd.DataFrame, label: str):
    break_bars = df[df["break_dir"] != 0]
    results = {}
    for h in CHECK_HORIZONS:
        sub = break_bars.dropna(subset=[f"fwd_ret_signed_{h}m"])
        ys = sub[f"fwd_ret_signed_{h}m"].to_numpy()
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "reclaim/fade" if res.point_estimate < 0 else "continuation"
        results[h] = (len(sub), res.point_estimate, res.p_value, lean, sig)
        print(f"    [{label}] horizon={h}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f} "
              f"[{lean}], p={res.p_value:.4f} [{sig}]")
    return results


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}\n")

    for k in ROBUSTNESS_K_VALUES:
        print(f"{'=' * 78}\nSWING_K = {k} (perturbation from the original K=3)\n{'=' * 78}")
        sig = build_signal(rth, swing_k=k)
        n_breaks = (sig["break_dir"] != 0).sum()
        print(f"  Total breaks (up+down pooled, full 2020-2025): {n_breaks:,}")

        dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
        val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

        print("  Development:")
        run_block(dev, "dev")
        print("  Validation:")
        run_block(val, "val")
        print()

    print("=" * 78)
    print("Robustness conclusion (Part I Sec 11 / Part II Sec II.7 threshold-artifact-risk check)")
    print("=" * 78)
    print("Original K=3 result (both gates passed at 5m/10m): dev p=0.0040/0.0020, val p=0.0407/0.0287,")
    print("both reclaim/fade-leaning. Compare whether K=2 and K=5 show the same sign and a comparable")
    print("magnitude, not necessarily the same exact significance level.")


if __name__ == "__main__":
    main()
