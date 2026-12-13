"""Year-by-year replication check on the activity-clustering-ratio magnitude
screen (`mnq_activity_clustering_ratio_magnitude_evidence_gathering.py`),
per the project's own recurring, hard-won discipline (Part I Sec 10/Sec 11):
a result that already passes an honest two-block split is checked against a
finer, per-year split before being treated as more than a two-block pass --
passing one split does not immunize against a finer one (see
`feedback_check_split_sample_before_trusting_pooled_result.md`).

Motivation for running this now rather than treating the two-block pass as
sufficient: the pooled screen's own clustering_ratio distribution shifted
materially between the development block (mean=311) and the validation
block (mean=516), consistent with MNQ's own trading volume and its
variability having grown substantially over 2020-2025 -- a genuine,
disclosed reason to check whether the magnitude relationship itself is
stable across individual years, not merely across the two three-year
blocks.

Scope, deliberately narrow to avoid adding a new multiple-testing burden:
PRIMARY unconditioned correlation only (test 1 of 2 from the parent
screen), 10-minute horizon only (the middle of the three tested), one cell
per year, 2020-2025. This is explicitly NOT a re-test of the parent
screen's own two pre-registered tests -- both already ran and their
results stand unchanged regardless of what this check finds.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from mnq_activity_clustering_ratio_magnitude_evidence_gathering import (
    BLOCK_SIZE,
    build_signal,
    to_rth,
)

HORIZON = 10
YEARS = range(2020, 2026)


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    sig = build_signal(rth)

    print(f"\nYear-by-year replication, PRIMARY unconditioned correlation, horizon={HORIZON}m only\n")
    for year in YEARS:
        yr = sig[sig.index.year == year].dropna(subset=["clustering_ratio", "vol_level", f"fwd_vol_{HORIZON}m"])
        yr = yr[yr["vol_level"] > 0]
        if len(yr) < 500:
            print(f"  {year}: too few obs (n={len(yr)}), skipping")
            continue
        cr = yr["clustering_ratio"].to_numpy()
        fv = yr[f"fwd_vol_{HORIZON}m"].to_numpy()
        res = block_bootstrap_correlation(cr.tolist(), fv.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig_flag = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {year}: n={len(yr):,}, r={res.point_estimate:+.4f}, p={res.p_value:.4f} [{sig_flag}], "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\nInterpretation note: printed here, not computed -- read the per-year signs/significance above")
    print("directly; no aggregate summary statistic is computed to avoid a second layer of undisclosed")
    print("post-hoc selection.")


if __name__ == "__main__":
    main()
