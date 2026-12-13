"""Runs the pre-registered idea #7 test
(reports/PHASE5_H7_ROUND_NUMBER_PREREGISTRATION.md): does a round-number
price level (multiple of 10.0 index points) show (H7a) a larger initial
resting queue at promotion, and (H7b) a higher sticky-classification
rate, than a non-round level? Reuses QueuePromotionClassifier unchanged
(same 2s window, sticky_ratio=1.0 as the existing idea #14/H22 test) and
its newly-added `.classified` retention list. 2020 data only
(discovery/falsification, RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol, iter_canonical_events
from engine.book_builder import BookBuilder
from engine.features.queue_promotion import QueuePromotionClassifier, is_round_number
from engine.features.significance import block_bootstrap_difference

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

CLASSIFICATION_WINDOW_NS = 2_000_000_000  # 2s, unchanged from idea #14/H22
STICKY_RATIO = 1.0
ROUND_INCREMENT = 10.0  # pre-registered
BOOTSTRAP_BLOCK_SIZE = 15  # unchanged from prior tests, for comparability
N_BOOTSTRAP = 2000


def run(path: Path, max_events: int = 300_000) -> dict:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    outright_volumes = {iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")}
    dominant = max(outright_volumes, key=outright_volumes.get)
    print(f"{path.name}: dominant outright = {raw_symbols[dominant]}", flush=True)

    builder = BookBuilder(strict=False)
    clf = QueuePromotionClassifier(
        dominant, classification_window_ns=CLASSIFICATION_WINDOW_NS, sticky_ratio=STICKY_RATIO
    )

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event, on_before_mutation=clf.on_before_mutation)
        clf.on_event(builder, event)
        n += 1
        if n >= max_events:
            break
    clf.flush()

    # sort by promotion time -- required for the block bootstrap to mean anything
    classified = sorted(clf.classified, key=lambda tp: tp.promoted_at_ts)
    round_group = [tp for tp in classified if is_round_number(tp.price, ROUND_INCREMENT)]
    nonround_group = [tp for tp in classified if not is_round_number(tp.price, ROUND_INCREMENT)]

    print(f"  events={n} total classified={len(classified)} "
          f"round={len(round_group)} ({len(round_group)/max(len(classified),1):.2%}) "
          f"non-round={len(nonround_group)}", flush=True)

    result = {"file": path.name, "n_round": len(round_group), "n_nonround": len(nonround_group)}

    # H7a: initial_size, round vs non-round
    if round_group and nonround_group:
        round_sizes = [tp.initial_size for tp in round_group]
        nonround_sizes = [tp.initial_size for tp in nonround_group]
        mean_round = sum(round_sizes) / len(round_sizes)
        mean_nonround = sum(nonround_sizes) / len(nonround_sizes)
        boot = block_bootstrap_difference(
            round_sizes, nonround_sizes,
            block_size_a=BOOTSTRAP_BLOCK_SIZE, block_size_b=BOOTSTRAP_BLOCK_SIZE,
            n_bootstrap=N_BOOTSTRAP,
        )
        print(f"  H7a initial_size: round_mean={mean_round:.3f} nonround_mean={mean_nonround:.3f} "
              f"diff={boot.point_estimate:+.3f} 95% CI=[{boot.ci_low:+.3f}, {boot.ci_high:+.3f}] "
              f"p={boot.p_value:.4f} {'SIGNIFICANT' if boot.significant_at_05 else 'not significant'}", flush=True)
        result["h7a_diff"] = boot.point_estimate
        result["h7a_p"] = boot.p_value
    else:
        print("  H7a: insufficient data (one group empty)", flush=True)

    # H7b: sticky rate, round vs non-round (as a 0/1 indicator, bootstrapped the same way)
    if round_group and nonround_group:
        round_sticky = [1.0 if tp.classification == "sticky" else 0.0 for tp in round_group]
        nonround_sticky = [1.0 if tp.classification == "sticky" else 0.0 for tp in nonround_group]
        rate_round = sum(round_sticky) / len(round_sticky)
        rate_nonround = sum(nonround_sticky) / len(nonround_sticky)
        boot = block_bootstrap_difference(
            round_sticky, nonround_sticky,
            block_size_a=BOOTSTRAP_BLOCK_SIZE, block_size_b=BOOTSTRAP_BLOCK_SIZE,
            n_bootstrap=N_BOOTSTRAP,
        )
        print(f"  H7b sticky_rate: round={rate_round:.4f} nonround={rate_nonround:.4f} "
              f"diff={boot.point_estimate:+.4f} 95% CI=[{boot.ci_low:+.4f}, {boot.ci_high:+.4f}] "
              f"p={boot.p_value:.4f} {'SIGNIFICANT' if boot.significant_at_05 else 'not significant'}", flush=True)
        result["h7b_diff"] = boot.point_estimate
        result["h7b_p"] = boot.p_value
    else:
        print("  H7b: insufficient data (one group empty)", flush=True)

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
