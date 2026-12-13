"""Runs the pre-registered H1-refined replication test
(reports/PHASE5_H1_POST_TOUCH_REPLICATION_PREREGISTRATION.md): re-runs
trial 12's post-touch replenishment classifier, completely unchanged,
on nine new 2020 days (the first full weekday trading day of every
2020 calendar month not already used by this cycle, selected before
looking at any result for them) to check whether the pulled->reversion
/ held->flat pattern found on 2020-01-02 replicates.

Reuses the exact `run()` function from
scripts/test_h1_post_touch_replenishment.py -- not a reimplementation
-- so the tooling, thresholds, and significance method are identical
to the original trial by construction.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from test_h1_post_touch_replenishment import run  # noqa: E402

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
    print("REPLICATION READING: sign of (pulled - held) at each horizon, usable days only")
    print("=" * 70)
    sign_counts = {"same_as_2020-01-02_reversion": 0, "opposite": 0}
    for r in results:
        if r.get("discounted"):
            continue
        for label, h in r.get("horizons", {}).items():
            if "diff" not in h:
                continue
            if h["diff"] < 0:
                sign_counts["same_as_2020-01-02_reversion"] += 1
            else:
                sign_counts["opposite"] += 1
    print(sign_counts)


if __name__ == "__main__":
    main()
