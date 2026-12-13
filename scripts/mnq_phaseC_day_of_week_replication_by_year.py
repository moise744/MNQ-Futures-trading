"""OHLC-Based Technical Edge Discovery Program -- replication check for
the MNQ Phase C day-of-week candidate's own Monday result (see
MNQ_OHLC_PHASEC_DAY_OF_WEEK_EVIDENCE_GATHERING.md).

Monday showed a positive lean in BOTH blocks, but the specific shape --
development not significant (p=0.093), validation significant (p=0.0033)
-- is exactly the pattern Part I Sec 10 explicitly names as suspicious,
not encouraging (development-insignificant/validation-significant is the
same shape as the FX Macro Nowcasting program's own EUR/USD Hypothesis OO,
which was ruled NOT SUPPORTED on that basis alone). This project's own
archived MBO-era MNQ track separately validated a genuine Monday-RTH
effect under a different data regime, which is a relevant precedent
(Part VI: cited as context, never restated as evidence for this program).
Given both the suspicious gate shape and the precedent, this checks
whether the validation-block Monday effect is broadly present year by
year or concentrated in one or two years, exactly the check already
applied to the Phase B swing-structure candidate.

Budget-free Discovery-phase work (RESEARCH_RULES.md Part II Sec II.12) -- no
variant budget consumed. Frozen construction, unmodified.
"""
from __future__ import annotations

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.mnq_phaseC_day_of_week_evidence_gathering import BLOCK_SIZE, build_daily_returns, to_rth

YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily_returns(rth)

    print(f"\n{'=' * 78}\nMonday RTH return, year-by-year (frozen construction, unmodified)")
    print("=" * 78)
    for year in YEARS:
        sub = daily[(daily.index.year == year) & (daily["day_of_week"] == 0)]
        ys = sub["daily_ret"].dropna().to_numpy()
        if len(ys) < 10:
            print(f"  {year}: too few obs (n={len(ys)}), skipping")
            continue
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "positive" if res.point_estimate > 0 else "negative"
        print(f"  {year}: n={len(ys):,}, mean_daily_ret={res.point_estimate:+.6f} [{lean}], "
              f"p={res.p_value:.4f} [{sig}]")

    print(f"\n{'=' * 78}\nReplication conclusion (Part I Sec 11)")
    print("=" * 78)
    print("Original 2-block result: dev p=0.0933 (not sig, positive), val p=0.0033 (SIGNIFICANT, positive).")
    print("Check whether the positive lean and significance recur broadly across years, or concentrate.")


if __name__ == "__main__":
    main()
