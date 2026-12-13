"""Runs the pre-registered idea #3 test
(reports/PHASE5_H3_SWEEP_DEPLETION_PREREGISTRATION.md): among genuine
multi-level sweeps (sweep_depth >= 3 consecutive same-direction
promotions within 1s of each other), does sticky-classified sweep
termination show more reversionary forward response than
pulled-classified sweep termination -- H22's original prediction,
re-tested specifically on the multi-level population idea #3
describes, rather than the largely single-tick population H22's
original test was overwhelmingly composed of? Reports the identical
comparison restricted to single-tick (depth==1) promotions as an
unscored diagnostic for direct comparison.

Reuses QueuePromotionClassifier unchanged (same 2s window,
sticky_ratio=1.0 as every prior test this cycle) plus its new opt-in
sweep_gap_ns/sweep_depth_threshold parameters. 2020 data only
(discovery/falsification, RESEARCH_RULES.md 0.20).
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

CLASSIFICATION_WINDOW_NS = 2_000_000_000  # 2s, unchanged from every prior test this cycle
STICKY_RATIO = 1.0
SWEEP_GAP_NS = 1_000_000_000  # 1s, pre-registered
SWEEP_DEPTH_THRESHOLD = 3
BOOTSTRAP_BLOCK_SIZE = 15
N_BOOTSTRAP = 2000
HORIZONS = ["100ms", "500ms", "1s", "5s", "30s"]


def _compare(label: str, tracker_a, tracker_b, name_a: str, name_b: str) -> dict:
    print(f"  {label}: {name_a} n={len(tracker_a.completed)} | {name_b} n={len(tracker_b.completed)}", flush=True)
    result = {}
    a_counts = count_by_horizon(tracker_a.completed, tracker_a.horizons_ns)
    b_counts = count_by_horizon(tracker_b.completed, tracker_b.horizons_ns)
    a_means = mean_by_horizon(tracker_a.completed, tracker_a.horizons_ns)
    b_means = mean_by_horizon(tracker_b.completed, tracker_b.horizons_ns)
    for h in HORIZONS:
        an, bn = a_counts[h], b_counts[h]
        am, bm = a_means[h], b_means[h]
        print(f"    [{h}] {name_a}: n={an} mean={am} | {name_b}: n={bn} mean={bm}", flush=True)
        if an < 2 or bn < 2:
            print(f"      -> insufficient resolved observations, skipping significance test", flush=True)
            result[h] = {f"{name_a}_n": an, f"{name_b}_n": bn, f"{name_a}_mean": am, f"{name_b}_mean": bm}
            continue
        a_vals = ordered_values_for_horizon(tracker_a.completed, h)
        b_vals = ordered_values_for_horizon(tracker_b.completed, h)
        boot = block_bootstrap_difference(
            a_vals, b_vals, block_size_a=BOOTSTRAP_BLOCK_SIZE, block_size_b=BOOTSTRAP_BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP,
        )
        tag = "SIGNIFICANT" if boot.significant_at_05 else "not significant"
        print(f"      diff({name_a}-{name_b})={boot.point_estimate:+.5f} "
              f"95% CI=[{boot.ci_low:+.5f}, {boot.ci_high:+.5f}] p={boot.p_value:.4f} {tag}", flush=True)
        result[h] = {
            f"{name_a}_n": an, f"{name_b}_n": bn, f"{name_a}_mean": am, f"{name_b}_mean": bm,
            "diff": boot.point_estimate, "p": boot.p_value, "significant": boot.significant_at_05,
        }
    return result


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
        sweep_gap_ns=SWEEP_GAP_NS,
        sweep_depth_threshold=SWEEP_DEPTH_THRESHOLD,
    )

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event, on_before_mutation=clf.on_before_mutation)
        clf.on_event(builder, event)
        n += 1
        if n >= max_events:
            break
    clf.flush()

    print(f"  events={n} total classified={len(clf.classified)} "
          f"sweep_sticky={clf.n_sweep_sticky} sweep_pulled={clf.n_sweep_pulled} "
          f"single_sticky={clf.n_single_sticky} single_pulled={clf.n_single_pulled}", flush=True)

    result = {"file": path.name, "n_sweep_sticky": clf.n_sweep_sticky, "n_sweep_pulled": clf.n_sweep_pulled,
              "n_single_sticky": clf.n_single_sticky, "n_single_pulled": clf.n_single_pulled}

    print("  -- H3 PRIMARY: sweep_sticky vs sweep_pulled --", flush=True)
    result["sweep"] = _compare("sweep", clf.sweep_sticky, clf.sweep_pulled, "sweep_sticky", "sweep_pulled")

    print("  -- diagnostic (unscored): single_sticky vs single_pulled --", flush=True)
    result["single"] = _compare("single", clf.single_sticky, clf.single_pulled, "single_sticky", "single_pulled")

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
