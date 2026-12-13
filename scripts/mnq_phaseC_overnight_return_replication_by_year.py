"""OHLC-Based Technical Edge Discovery Program -- replication check for
the overnight-return -> first-half-hour near-miss found in the Liu & Tse
literature screen (see MNQ_OHLC_LITERATURE_OVERNIGHT_RETURN_LIUTSE_
EVIDENCE_GATHERING.md). Development showed r=-0.1039, p=0.070 (close to
but not below 0.05); validation showed r=-0.0989, p=0.1207 -- consistent
sign, neither individually significant. A deliberate, disclosed exception
to this session's own "only replicate gate-passers" rule, justified by
the directional consistency and closeness of both blocks to significance
-- checking whether this near-miss is broadly present across years or
concentrated in one, exactly as done for the swing-structure and
day-of-week candidates earlier this session.

Budget-free Discovery-phase work (RESEARCH_RULES.md Part II Sec II.12) -- no
variant budget consumed. Frozen construction, unmodified.
"""
from __future__ import annotations

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from scripts.mnq_phaseC_overnight_return_literature_evidence_gathering import BLOCK_SIZE, build_daily, to_rth

YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily(rth)

    print(f"\n{'=' * 78}\nOvernight return -> first-half-hour return, year-by-year")
    print("=" * 78)
    for year in YEARS:
        sub = daily[(daily.index.year == year)].dropna(subset=["overnight_ret", "first_half_hour_ret"])
        xs = sub["overnight_ret"].to_numpy()
        ys = sub["first_half_hour_ret"].to_numpy()
        if len(sub) < 30:
            print(f"  {year}: too few obs (n={len(sub)}), skipping")
            continue
        res = block_bootstrap_correlation(xs.tolist(), ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        lean = "reversal (matches Liu&Tse)" if res.point_estimate < 0 else "continuation (contradicts)"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {year}: n={len(sub):,}, r={res.point_estimate:+.4f} [{lean}], p={res.p_value:.4f} [{sig}]")

    print(f"\n{'=' * 78}\nReplication conclusion (Part I Sec 11)")
    print("=" * 78)
    print("Original 2-block result: dev r=-0.1039 p=0.070, val r=-0.0989 p=0.1207, both reversal-leaning,")
    print("neither individually significant. Check whether the reversal lean recurs broadly across years.")


if __name__ == "__main__":
    main()
