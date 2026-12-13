"""Runs the pre-registered idea #1 test
(reports/PHASE5_H1_THIN_BOOK_IMPACT_PREREGISTRATION.md): among 1-lot
aggressor trades, is the aggressor-signed forward price response
(engine.features.regime.PriceResponseEstimator's convention: positive
= impact persists in the aggressor's favor) more positive when the
touched level's pre-trade displayed depth is thin (<=5 contracts) than
when it's thick (>=15 contracts)?

Reuses MarkoutTracker unchanged via the new ThinBookImpactClassifier.
2020 data only (discovery/falsification, RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol, iter_canonical_events
from engine.book_builder import BookBuilder
from engine.features.markout import count_by_horizon, mean_by_horizon
from engine.features.significance import block_bootstrap_difference, ordered_values_for_horizon
from engine.features.thin_book_impact import ThinBookImpactClassifier

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

THIN_THRESHOLD = 5
THICK_THRESHOLD = 15
TRADE_SIZE_FILTER = 1
BOOTSTRAP_BLOCK_SIZE = 15
N_BOOTSTRAP = 2000
HORIZONS = ["100ms", "500ms", "1s", "5s", "30s"]


def run(path: Path, max_events: int = 300_000) -> dict:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    outright_volumes = {iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")}
    dominant = max(outright_volumes, key=outright_volumes.get)
    print(f"{path.name}: dominant outright = {raw_symbols[dominant]}", flush=True)

    builder = BookBuilder(strict=False)
    clf = ThinBookImpactClassifier(
        dominant, thin_threshold=THIN_THRESHOLD, thick_threshold=THICK_THRESHOLD, trade_size_filter=TRADE_SIZE_FILTER
    )

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event, on_before_mutation=clf.on_before_mutation)
        clf.on_event(builder, event)
        n += 1
        if n >= max_events:
            break
    clf.flush()

    print(f"  events={n} n_thin={clf.n_thin} n_thick={clf.n_thick} n_excluded_middle={clf.n_excluded_middle}", flush=True)

    result = {"file": path.name, "n_thin": clf.n_thin, "n_thick": clf.n_thick, "horizons": {}}

    if clf.n_thin < 2 or clf.n_thick < 2:
        print("  UNTESTABLE: insufficient thin and/or thick observations for a significance test", flush=True)
        result["untestable"] = True
        return result

    thin_counts = count_by_horizon(clf.thin.completed, clf.thin.horizons_ns)
    thick_counts = count_by_horizon(clf.thick.completed, clf.thick.horizons_ns)
    thin_means = mean_by_horizon(clf.thin.completed, clf.thin.horizons_ns)
    thick_means = mean_by_horizon(clf.thick.completed, clf.thick.horizons_ns)

    for label in HORIZONS:
        tn, kn = thin_counts[label], thick_counts[label]
        tm, km = thin_means[label], thick_means[label]
        print(f"  [{label}] thin: n={tn} mean={tm} | thick: n={kn} mean={km}", flush=True)
        if tn < 2 or kn < 2:
            print(f"    -> insufficient resolved observations, skipping significance test", flush=True)
            result["horizons"][label] = {"thin_n": tn, "thick_n": kn, "thin_mean": tm, "thick_mean": km}
            continue
        thin_vals = ordered_values_for_horizon(clf.thin.completed, label)
        thick_vals = ordered_values_for_horizon(clf.thick.completed, label)
        boot = block_bootstrap_difference(
            thin_vals, thick_vals, block_size_a=BOOTSTRAP_BLOCK_SIZE, block_size_b=BOOTSTRAP_BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP,
        )
        tag = "SIGNIFICANT" if boot.significant_at_05 else "not significant"
        print(f"    diff(thin-thick)={boot.point_estimate:+.5f} "
              f"95% CI=[{boot.ci_low:+.5f}, {boot.ci_high:+.5f}] p={boot.p_value:.4f} {tag}", flush=True)
        result["horizons"][label] = {
            "thin_n": tn, "thick_n": kn, "thin_mean": tm, "thick_mean": km,
            "diff": boot.point_estimate, "p": boot.p_value, "significant": boot.significant_at_05,
        }

    print(flush=True)
    return result


def main():
    targets = [
        DATA_DIR / "glbx-mdp3-mnq-mbo-2020-01-02.dbn.zst",
        DATA_DIR / "glbx-mdp3-mnq-mbo-2020-03-13.dbn.zst",
        DATA_DIR / "glbx-mdp3-mnq-mbo-2020-06-15.dbn.zst",
        DATA_DIR / "glbx-mdp3-mnq-mbo-2020-03-20.dbn.zst",
    ]
    results = []
    for path in targets:
        if not path.exists():
            print(f"SKIP (missing): {path}")
            continue
        results.append(run(path))

    print("=" * 70)
    print("SUMMARY across all days")
    print("=" * 70)
    for r in results:
        print(r)


if __name__ == "__main__":
    main()
