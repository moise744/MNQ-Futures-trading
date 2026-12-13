"""Runs the pre-registered H7c replication
(reports/PHASE5_H7C_ROUND_NUMBER_REPLICATION_PREREGISTRATION.md): re-runs
idea #7's H7c round-number forward-response classifier, completely
unchanged, on the same nine 2020 days already used for the idea
#1-refined/idea #15/idea #14/H22 replications, to check whether the
"round numbers are more reversionary" pattern (INCONCLUSIVE on the
original four days) replicates with more power.

Reuses the exact `run()` function from
scripts/test_h7c_round_number_response.py -- not a reimplementation --
so the tooling, thresholds, and significance method are identical to
the original trial by construction.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from test_h7c_round_number_response import run  # noqa: E402

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

NEW_DAYS = [
    "glbx-mdp3-mnq-mbo-2020-02-03.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-04-01.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-05-01.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-07-01.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-08-03.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-09-01.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-10-01.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-11-02.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-12-01.dbn.zst",
]

ORIGINAL_DAYS_DIRECTION = {
    # sign of the collapsed-short-horizon diff on the original 4 days, for reference in the summary
    "2020-01-02": "negative", "2020-03-13": "negative", "2020-06-15": "positive", "2020-03-20": "negative",
}


def main():
    results = []
    for name in NEW_DAYS:
        path = DATA_DIR / name
        if not path.exists():
            print(f"SKIP (missing): {path}")
            continue
        results.append(run(path))

    print("=" * 70)
    print("SUMMARY across all nine new days")
    print("=" * 70)
    for r in results:
        print(r)

    print("\n" + "=" * 70)
    print("REPLICATION READING (per pre-registration Sec.4): sign of (round - nonround) diff")
    print("at each of the 3 independent horizons (collapsed-short, 5s, 30s), usable days only")
    print("=" * 70)

    independent_horizons = ["100ms", "5s", "30s"]  # 100ms/500ms/1s numerically identical, per H7c's own note
    day_signs = {}
    day_sig_count = {}
    for r in results:
        signs = []
        sig = 0
        for label in independent_horizons:
            h = r["horizons"].get(label, {})
            if "diff" not in h:
                continue
            signs.append("negative" if h["diff"] < 0 else "positive")
            if h.get("p", 1.0) < 0.05 and h["diff"] < 0:
                sig += 1
        day_signs[r["file"]] = signs
        day_sig_count[r["file"]] = sig
        majority_negative = signs.count("negative") > len(signs) / 2 if signs else None
        print(f"{r['file']}: horizon signs={signs} majority_negative={majority_negative} "
              f"significant_negative_horizons={sig}")

    days_majority_negative = sum(
        1 for signs in day_signs.values() if signs and signs.count("negative") > len(signs) / 2
    )
    days_with_a_significant_negative_horizon = sum(1 for c in day_sig_count.values() if c > 0)
    usable_days = sum(1 for signs in day_signs.values() if signs)

    print(f"\nNew days usable: {usable_days} of {len(results)}")
    print(f"New days with majority-negative horizons: {days_majority_negative} of {usable_days}")
    print(f"New days with >=1 significant negative horizon: {days_with_a_significant_negative_horizon}")
    print(f"\nOriginal 4-day result (for reference): 3/4 days majority-negative, "
          f"1/4 days significant (2020-03-13)")
    total_sig_days = days_with_a_significant_negative_horizon + 1  # + 2020-03-13 from the original set
    print(f"\nCombined across all 13 days: total days with >=1 significant negative horizon = "
          f"{total_sig_days} (pre-registered confirmation bar: >=2)")


if __name__ == "__main__":
    main()
