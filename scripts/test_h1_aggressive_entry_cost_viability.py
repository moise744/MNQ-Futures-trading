"""Runs the pre-registered aggressive-entry cost-viability check for idea
#1-refined (reports/PHASE5_H1_AGGRESSIVE_ENTRY_COST_VIABILITY_PREREGISTRATION.md).

Reuses scripts/test_h1_post_touch_replenishment.py's and
scripts/test_h1_post_touch_replication.py's exact `run()` function and
day lists -- zero new classifier code. The only new logic is extracting
each day's `pulled_mean` (already computed internally by `run()`, via
`mean_by_horizon`, but not previously reported as its own headline
number) and applying the sign-flip + cost comparison fixed in the
pre-registration's Sec.3/4.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from test_h1_post_touch_replenishment import run  # noqa: E402

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

ALL_DAYS = [
    "glbx-mdp3-mnq-mbo-2020-01-02.dbn.zst",  # original trial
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

# Independent-horizon convention (100ms/500ms/1s numerically identical at this tick size,
# per this cycle's own established finding -- H7c, idea #14/H22).
INDEPENDENT_HORIZONS = ["100ms", "5s", "30s"]
COST_LEVELS = {"LOW": 0.5, "MEDIUM": 1.0, "HIGH": 2.0}  # round-trip points, per H16/Q28


def main():
    results = []
    for name in ALL_DAYS:
        path = DATA_DIR / name
        if not path.exists():
            print(f"SKIP (missing): {path}")
            continue
        results.append(run(path))

    print("=" * 70)
    print("AGGRESSIVE-ENTRY FADER ECONOMICS: fader_points = -pulled_mean, per day/horizon")
    print("=" * 70)

    day_cells = {}
    for r in results:
        if r.get("discounted"):
            print(f"{r['file']}: DISCOUNTED (held or pulled below reliability floor) -- excluded")
            continue
        cells = {}
        for label in INDEPENDENT_HORIZONS:
            h = r["horizons"].get(label, {})
            if "pulled_mean" not in h or h.get("pulled_n", 0) < 2:
                continue
            fader_points = -h["pulled_mean"]
            cells[label] = fader_points
            clears = {lvl: fader_points >= cost for lvl, cost in COST_LEVELS.items()}
            print(f"{r['file']} [{label}] pulled_n={h['pulled_n']} pulled_mean={h['pulled_mean']:+.4f} "
                  f"-> fader_points={fader_points:+.4f} clears={clears}")
        if cells:
            day_cells[r["file"]] = cells

    print("\n" + "=" * 70)
    print("DECISION RULE (Sec.5): majority of usable days clearing a cost level at a majority of horizons")
    print("=" * 70)

    usable_days = len(day_cells)
    for level, cost in COST_LEVELS.items():
        days_clearing_majority = 0
        for day, cells in day_cells.items():
            n_clear = sum(1 for v in cells.values() if v >= cost)
            if cells and n_clear > len(cells) / 2:
                days_clearing_majority += 1
        verdict = "CONFIRMED" if days_clearing_majority > usable_days / 2 else "NOT SUPPORTED"
        print(f"{level} (${cost}pt round trip): {days_clearing_majority} of {usable_days} usable days "
              f"clear a majority of horizons -> {verdict}")


if __name__ == "__main__":
    main()
