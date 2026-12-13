"""Runs the pre-registered idea #13 reframed test
(reports/PHASE6_H13_STRESS_INTENSITY_PREREGISTRATION.md): does Kyle's
lambda magnitude separate historically-documented, exogenously-dated
market-stress days (the four 2020 S&P 500 circuit-breaker halt days --
March 9, 12, 16, 18) from ordinary days?

Reuses compute_lambda() from scripts/test_h13_regime_conditioning.py
unchanged. Calm-day and original crash-window lambda values are reused
verbatim from already-published reports, not recomputed. 2020 data
only (discovery/falsification, RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from test_h13_regime_conditioning import compute_lambda  # noqa: E402

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

CIRCUIT_BREAKER_DAYS = [
    "glbx-mdp3-mnq-mbo-2020-03-09.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-03-12.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-03-16.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-03-18.dbn.zst",
]

# Reused verbatim, not recomputed -- see pre-registration Sec. 2.
ALREADY_KNOWN_CALM = {
    "2020-01-02 (original calm anchor)": 0.040,
    "2020-02-19 (trial 6 replication)": 0.042,
    "2020-05-20 (trial 6 replication)": 0.067,
    "2020-08-19 (trial 6 replication)": 0.039,
    "2020-11-18 (trial 6 replication)": 0.067,
}
ALREADY_KNOWN_CRASH_WINDOW = {
    "2020-03-13 (original exploratory)": 0.203,
    "2020-03-20 (original exploratory)": 0.285,
}


def main():
    new_results = {}
    for name in CIRCUIT_BREAKER_DAYS:
        path = DATA_DIR / name
        if not path.exists():
            print(f"SKIP (missing): {path}")
            continue
        print("=" * 70)
        print(f"DAY: {name}")
        print("=" * 70)
        lam = compute_lambda(path)
        new_results[name] = abs(lam) if lam is not None else None

    print("\n" + "=" * 70)
    print("HEADLINE: |lambda| by group")
    print("=" * 70)
    print("Calm days (already known):")
    for label, v in ALREADY_KNOWN_CALM.items():
        print(f"  {label}: |lambda|={v:.3f}")
    calm_max = max(ALREADY_KNOWN_CALM.values())
    print(f"  -> calm cluster max = {calm_max:.3f}")

    print("\nCircuit-breaker days (new, this test):")
    for name, v in new_results.items():
        tag = "ABOVE calm cluster" if (v is not None and v > calm_max) else "NOT above calm cluster"
        print(f"  {name}: |lambda|={v} -> {tag}")

    print("\nAlready-known crash-window days (reference, not recomputed):")
    for label, v in ALREADY_KNOWN_CRASH_WINDOW.items():
        print(f"  {label}: |lambda|={v:.3f}")

    n_above = sum(1 for v in new_results.values() if v is not None and v > calm_max)
    n_total = len(new_results)
    print(f"\nVERDICT INPUT: {n_above} of {n_total} new circuit-breaker days show |lambda| above the calm cluster max ({calm_max:.3f})")


if __name__ == "__main__":
    main()
