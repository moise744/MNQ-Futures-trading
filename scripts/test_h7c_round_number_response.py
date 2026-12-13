"""Runs the pre-registered idea #7 sub-test H7c
(reports/PHASE5_H7C_ROUND_NUMBER_FORWARD_RESPONSE_PREREGISTRATION.md):
following a best-price promotion, does landing on a round-number price
(multiple of 10.0 index points) show a more reversionary (more
negative, by the continuation/reversion sign convention already
established and tested in engine/features/queue_promotion.py) forward
price response than landing on a non-round price? Independent of the
sticky/pulled/ambiguous classification used by H7a/H7b/idea #14/H22 --
an orthogonal partition of the same promotion events by roundness of
the landing price alone. Reuses QueuePromotionClassifier's new opt-in
`round_increment` parameter unchanged from H7a/H7b's 2s window /
sticky_ratio=1.0. 2020 data only (discovery/falsification, RESEARCH_RULES.md
0.20), same four days as H7a/H7b for direct comparability.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol, iter_canonical_events
from engine.book_builder import BookBuilder
from engine.features.markout import count_by_horizon, mean_by_horizon
from engine.features.queue_promotion import QueuePromotionClassifier
from engine.features.significance import block_bootstrap_difference, ordered_values_for_horizon

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

CLASSIFICATION_WINDOW_NS = 2_000_000_000  # 2s, unchanged from H7a/H7b/idea #14/H22
STICKY_RATIO = 1.0
ROUND_INCREMENT = 10.0  # pre-registered
BOOTSTRAP_BLOCK_SIZE = 15  # unchanged from prior tests, for comparability
N_BOOTSTRAP = 2000
HORIZONS = ["100ms", "500ms", "1s", "5s", "30s"]


def run(path: Path, max_events: int = 300_000) -> dict:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    outright_volumes = {iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")}
    dominant = max(outright_volumes, key=outright_volumes.get)
    print(f"{path.name}: dominant outright = {raw_symbols[dominant]}", flush=True)

    builder = BookBuilder(strict=False)
    clf = QueuePromotionClassifier(
        dominant,
        classification_window_ns=CLASSIFICATION_WINDOW_NS,
        sticky_ratio=STICKY_RATIO,
        round_increment=ROUND_INCREMENT,
    )

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event, on_before_mutation=clf.on_before_mutation)
        clf.on_event(builder, event)
        n += 1
        if n >= max_events:
            break
    clf.flush()

    n_round = len(clf.round.completed)
    n_nonround = len(clf.nonround.completed)
    print(f"  events={n} round_promotions={n_round} nonround_promotions={n_nonround}", flush=True)

    round_counts = count_by_horizon(clf.round.completed, clf.round.horizons_ns)
    nonround_counts = count_by_horizon(clf.nonround.completed, clf.nonround.horizons_ns)
    round_means = mean_by_horizon(clf.round.completed, clf.round.horizons_ns)
    nonround_means = mean_by_horizon(clf.nonround.completed, clf.nonround.horizons_ns)

    result = {"file": path.name, "n_round": n_round, "n_nonround": n_nonround, "horizons": {}}

    for label in HORIZONS:
        rc, nc = round_counts[label], nonround_counts[label]
        rm, nm = round_means[label], nonround_means[label]
        print(f"  [{label}] round: n={rc} mean={rm} | nonround: n={nc} mean={nm}", flush=True)
        if rc < 2 or nc < 2:
            print(f"    -> insufficient resolved observations for significance test, skipping", flush=True)
            result["horizons"][label] = {"round_n": rc, "nonround_n": nc, "round_mean": rm, "nonround_mean": nm}
            continue
        round_vals = ordered_values_for_horizon(clf.round.completed, label)
        nonround_vals = ordered_values_for_horizon(clf.nonround.completed, label)
        boot = block_bootstrap_difference(
            round_vals, nonround_vals,
            block_size_a=BOOTSTRAP_BLOCK_SIZE, block_size_b=BOOTSTRAP_BLOCK_SIZE,
            n_bootstrap=N_BOOTSTRAP,
        )
        tag = "SIGNIFICANT" if boot.significant_at_05 else "not significant"
        print(f"    diff(round-nonround)={boot.point_estimate:+.5f} "
              f"95% CI=[{boot.ci_low:+.5f}, {boot.ci_high:+.5f}] p={boot.p_value:.4f} {tag}", flush=True)
        result["horizons"][label] = {
            "round_n": rc, "nonround_n": nc, "round_mean": rm, "nonround_mean": nm,
            "diff": boot.point_estimate, "p": boot.p_value,
            "ci_low": boot.ci_low, "ci_high": boot.ci_high,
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
