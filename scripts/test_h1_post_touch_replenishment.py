"""Runs the pre-registered H1-refined test
(reports/PHASE5_H1_POST_TOUCH_REPLENISHMENT_PREREGISTRATION.md): among
THICK-classified 1-lot touches (idea #1's own existing thin/thick
split, unchanged), does the touched level's subsequent fill/cancel
behavior over a 2s window ("held" vs. "pulled", the identical
accounting logic already validated in
engine.features.queue_promotion.QueuePromotionClassifier) predict the
sign/magnitude of forward price impact -- specifically, does "pulled"
show more continuation-favoring impact than "held"?

Reuses ThinBookImpactClassifier's new opt-in post_touch_window_ns
extension. Same four 2020 days, same thin/thick thresholds and 1-lot
filter as session 18's original H1 test (discovery/falsification only,
RESEARCH_RULES.md 0.20).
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
POST_TOUCH_WINDOW_NS = 2_000_000_000  # 2s, unchanged from every classification test this cycle
BOOTSTRAP_BLOCK_SIZE = 15
N_BOOTSTRAP = 2000
HORIZONS = ["100ms", "500ms", "1s", "5s", "30s"]
MIN_RELIABLE_N = 3  # n<=2 discounted, matching idea #4/#1's own precedent


def run(path: Path, max_events: int = 300_000) -> dict:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    outright_volumes = {iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")}
    dominant = max(outright_volumes, key=outright_volumes.get)
    print(f"{path.name}: dominant outright = {raw_symbols[dominant]}", flush=True)

    builder = BookBuilder(strict=False)
    clf = ThinBookImpactClassifier(
        dominant, thin_threshold=THIN_THRESHOLD, thick_threshold=THICK_THRESHOLD, trade_size_filter=TRADE_SIZE_FILTER,
        post_touch_window_ns=POST_TOUCH_WINDOW_NS,
    )

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event, on_before_mutation=clf.on_before_mutation)
        clf.on_event(builder, event)
        n += 1
        if n >= max_events:
            break
    clf.flush()

    print(f"  events={n} n_thick={clf.n_thick} -> held={clf.n_thick_held} "
          f"pulled={clf.n_thick_pulled} ambiguous={clf.n_thick_ambiguous}", flush=True)

    result = {
        "file": path.name, "n_thick": clf.n_thick,
        "n_held": clf.n_thick_held, "n_pulled": clf.n_thick_pulled, "n_ambiguous": clf.n_thick_ambiguous,
        "horizons": {},
    }

    if clf.n_thick_held < MIN_RELIABLE_N or clf.n_thick_pulled < MIN_RELIABLE_N:
        print(f"  DISCOUNTED: held={clf.n_thick_held} or pulled={clf.n_thick_pulled} below "
              f"reliability floor (n<{MIN_RELIABLE_N})", flush=True)
        result["discounted"] = True
        return result

    held_counts = count_by_horizon(clf.thick_held.completed, clf.thick_held.horizons_ns)
    pulled_counts = count_by_horizon(clf.thick_pulled.completed, clf.thick_pulled.horizons_ns)
    held_means = mean_by_horizon(clf.thick_held.completed, clf.thick_held.horizons_ns)
    pulled_means = mean_by_horizon(clf.thick_pulled.completed, clf.thick_pulled.horizons_ns)

    for label in HORIZONS:
        hn, pn = held_counts[label], pulled_counts[label]
        hm, pm = held_means[label], pulled_means[label]
        print(f"  [{label}] held: n={hn} mean={hm} | pulled: n={pn} mean={pm}", flush=True)
        if hn < 2 or pn < 2:
            print("    -> insufficient resolved observations, skipping significance test", flush=True)
            result["horizons"][label] = {"held_n": hn, "pulled_n": pn, "held_mean": hm, "pulled_mean": pm}
            continue
        held_vals = ordered_values_for_horizon(clf.thick_held.completed, label)
        pulled_vals = ordered_values_for_horizon(clf.thick_pulled.completed, label)
        boot = block_bootstrap_difference(
            pulled_vals, held_vals, block_size_a=BOOTSTRAP_BLOCK_SIZE, block_size_b=BOOTSTRAP_BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP,
        )
        tag = "SIGNIFICANT" if boot.significant_at_05 else "not significant"
        prediction = "PREDICTED direction (pulled > held)" if boot.point_estimate > 0 else "WRONG direction"
        print(f"    diff(pulled-held)={boot.point_estimate:+.5f} "
              f"95% CI=[{boot.ci_low:+.5f}, {boot.ci_high:+.5f}] p={boot.p_value:.4f} {tag}, {prediction}", flush=True)
        result["horizons"][label] = {
            "held_n": hn, "pulled_n": pn, "held_mean": hm, "pulled_mean": pm,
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
