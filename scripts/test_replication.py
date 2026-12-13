"""Runs the pre-registered replication test
(reports/PHASE5_REPLICATION_PREREGISTRATION.md): re-runs idea #18 and
idea #14/H22, unchanged, on two new 2020 days (one calm-type, one
stress-type, selected before looking at any result for them) to check
whether the calm/stress regime split found in sessions 6-8 replicates.

Reuses the exact `run()` functions from the original test scripts --
not a reimplementation -- so the tooling, parameters, and significance
method are identical to the original trials by construction.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from test_h18_flow_persistence import run as run_h18  # noqa: E402
from test_h22_queue_promotion import run as run_h22  # noqa: E402

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

NEW_CALM_TYPE_DAY = DATA_DIR / "glbx-mdp3-mnq-mbo-2020-06-15.dbn.zst"
NEW_STRESS_TYPE_DAY = DATA_DIR / "glbx-mdp3-mnq-mbo-2020-03-20.dbn.zst"


def main():
    print("=" * 70)
    print("IDEA #18 (flow persistence) replication")
    print("=" * 70)
    for path, label in [(NEW_CALM_TYPE_DAY, "calm-type"), (NEW_STRESS_TYPE_DAY, "stress-type")]:
        if not path.exists():
            print(f"SKIP (missing): {path}")
            continue
        print(f"--- {label}: {path.name} ---")
        run_h18(path)

    print("=" * 70)
    print("IDEA #14/H22 (queue-promotion) replication")
    print("=" * 70)
    for path, label in [(NEW_CALM_TYPE_DAY, "calm-type"), (NEW_STRESS_TYPE_DAY, "stress-type")]:
        if not path.exists():
            print(f"SKIP (missing): {path}")
            continue
        print(f"--- {label}: {path.name} ---")
        run_h22(path)


if __name__ == "__main__":
    main()
