"""Runs the pre-registered idea #14/H22 replication test
(reports/PHASE5_H22_QUEUE_PROMOTION_REPLICATION_PREREGISTRATION.md):
re-runs QueuePromotionClassifier, completely unchanged, on the nine new
2020 days already established in
reports/PHASE5_H1_POST_TOUCH_REPLICATION_PREREGISTRATION.md, to check
whether the "real, directionally consistent, but power-limited"
reading of the original two-day extension holds up with more data.

Reuses the exact `run()` function from
scripts/test_h22_queue_promotion.py -- not a reimplementation.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from test_h22_queue_promotion import run  # noqa: E402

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

SHORT_HORIZONS = ["100ms", "500ms", "1s", "5s"]  # 30s excluded from scoring per pre-registration Sec. 4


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
    print("REPLICATION READING: prediction_holds and significance at short horizons (100ms-5s)")
    print("=" * 70)
    holds = 0
    fails = 0
    sig_predicted = 0
    sig_wrong = 0
    for r in results:
        for label, h in r.get("horizons", {}).items():
            if label not in SHORT_HORIZONS:
                continue
            if h["prediction_holds"]:
                holds += 1
            else:
                fails += 1
            if h["significant"]:
                if h["prediction_holds"]:
                    sig_predicted += 1
                else:
                    sig_wrong += 1
    print({"prediction_holds_cells": holds, "prediction_fails_cells": fails,
           "significant_predicted_direction": sig_predicted, "significant_wrong_direction": sig_wrong})


if __name__ == "__main__":
    main()
