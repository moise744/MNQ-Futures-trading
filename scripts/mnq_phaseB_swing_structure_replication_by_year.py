"""OHLC-Based Technical Edge Discovery Program -- replication check for
the MNQ Phase B swing-structure-break candidate (see
MNQ_OHLC_PHASEB_SWING_STRUCTURE_BREAK_EVIDENCE_GATHERING.md), following
the robustness/parameter-perturbation check already run (K=2/K=5 vs. the
original K=3 -- direction held across all 12 cells).

Per Part I Sec 11: "A promising candidate should be tested beyond its own
original development/validation split when data permits -- different
years, different volatility/trend/ranging regimes." The original 2-block
split (dev 2020-2022, validation 2023-2025) leaves open whether the
reclaim/fade effect is broadly present across the whole period or driven
by one or two unusual years (e.g. the COVID crash/recovery year, or the
2022 rate-hiking selloff -- both flagged as an open, undecided question
in the Phase A screens' own reports). This replication tests the
IDENTICAL frozen K=3 construction, unmodified, split by calendar year
instead of by the original dev/validation boundary, reporting the two
horizons (5m, 10m) that passed both original gates.

Budget-free Discovery-phase work (RESEARCH_RULES.md Part II Sec II.12) -- no
variant budget consumed. The construction itself is NOT modified from
the original (Part II Sec II.12's own Discovery/Validation separation --
this is a replication check on an already-frozen candidate, not a new
Discovery-phase search).
"""
from __future__ import annotations

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.mnq_phaseB_swing_structure_break_evidence_gathering import (
    BLOCK_SIZE,
    SWING_K,
    build_signal,
    to_rth,
)

CHECK_HORIZONS = [5, 10]
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


def run_year(df: pd.DataFrame, year: int):
    year_df = df[df.index.year == year]
    break_bars = year_df[year_df["break_dir"] != 0]
    print(f"\n  --- {year} (n breaks={len(break_bars):,}) ---")
    for h in CHECK_HORIZONS:
        sub = break_bars.dropna(subset=[f"fwd_ret_signed_{h}m"])
        if len(sub) < 30:
            print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue
        ys = sub[f"fwd_ret_signed_{h}m"].to_numpy()
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        lean = "reclaim/fade" if res.point_estimate < 0 else "continuation"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f} [{lean}], "
              f"p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}")

    sig = build_signal(rth, swing_k=SWING_K)

    print(f"\n{'=' * 78}\nYear-by-year replication, SWING_K={SWING_K} (frozen construction, unmodified)")
    print("=" * 78)
    for year in YEARS:
        run_year(sig, year)

    print(f"\n{'=' * 78}\nReplication conclusion (Part I Sec 11)")
    print("=" * 78)
    print("Original 2-block result: dev(2020-22) p=0.0040/0.0020, val(2023-25) p=0.0407/0.0287,")
    print("both reclaim/fade. Check whether the reclaim/fade lean and rough magnitude recur across")
    print("most individual years, or concentrate in only one or two -- a broadly-present effect is")
    print("a materially stronger replication result than one carried by a single unusual year.")


if __name__ == "__main__":
    main()
