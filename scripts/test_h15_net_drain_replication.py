"""Runs the pre-registered idea #15 replication test
(reports/PHASE5_H15_NET_DRAIN_REPLICATION_PREREGISTRATION.md): re-runs
NetDrainTracker, completely unchanged, on the nine new 2020 days
already established in
reports/PHASE5_H1_POST_TOUCH_REPLICATION_PREREGISTRATION.md, to check
whether the single strong day (2020-01-02) from trial 8 was a
well-powered real effect or a one-day coincidence.

Reuses the exact `run()` function from scripts/test_h15_net_drain.py --
not a reimplementation.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from test_h15_net_drain import run  # noqa: E402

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
    print("REPLICATION READING: sign of (case - control) diff, testable days only")
    print("=" * 70)
    same_sign = 0
    opposite = 0
    sig_predicted = 0
    sig_wrong = 0
    for r in results:
        if r.get("untestable"):
            continue
        if r["diff"] < 0:
            same_sign += 1
        else:
            opposite += 1
        if r["significant"]:
            if r["diff"] < 0:
                sig_predicted += 1
            else:
                sig_wrong += 1
    print({"same_sign_as_2020-01-02": same_sign, "opposite": opposite,
           "significant_predicted_direction": sig_predicted, "significant_wrong_direction": sig_wrong})


if __name__ == "__main__":
    main()
