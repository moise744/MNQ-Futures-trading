"""Runs the pre-registered idea #14/H22 test
(reports/PHASE5_H22_QUEUE_PROMOTION_PREREGISTRATION.md): compares
forward price response for "sticky" (absorbed) vs "pulled" (reset)
queue-promoted levels, on 2020 data only (discovery/falsification,
RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol, iter_canonical_events
from engine.book_builder import BookBuilder
from engine.features.queue_promotion import QueuePromotionClassifier
from engine.features.significance import block_bootstrap_difference, ordered_values_for_horizon

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

CLASSIFICATION_WINDOW_NS = 2_000_000_000  # 2s, pre-registered, not tuned
STICKY_RATIO = 1.0

# Same block-bootstrap parameters and rationale as scripts/test_h18_flow_persistence.py.
BOOTSTRAP_BLOCK_SIZE = 15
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

    print(f"  events={n} total promotions={clf.n_promotions} "
          f"(sticky={clf.n_sticky}, pulled={clf.n_pulled}, ambiguous={clf.n_ambiguous})", flush=True)

    for label in ("sticky", "pulled", "ambiguous"):
        curve = clf.curve(label)
        counts = clf.counts(label)
        print(f"  {label} R(h): {curve}", flush=True)
        print(f"  {label} resolved-N: {counts}", flush=True)

    sticky_curve = clf.curve("sticky")
    pulled_curve = clf.curve("pulled")
    print("  per-horizon comparison (sticky vs pulled), with block-bootstrap significance:", flush=True)
    per_horizon: dict = {}
    for h in sticky_curve:
        sv, pv = sticky_curve.get(h), pulled_curve.get(h)
        if sv is None or pv is None:
            print(f"    {h}: insufficient data", flush=True)
            continue
        prediction_holds = sv < pv
        s_vals = ordered_values_for_horizon(clf.sticky.completed, h)
        p_vals = ordered_values_for_horizon(clf.pulled.completed, h)
        boot = block_bootstrap_difference(
            s_vals, p_vals,
            block_size_a=BOOTSTRAP_BLOCK_SIZE, block_size_b=BOOTSTRAP_BLOCK_SIZE,
            n_bootstrap=N_BOOTSTRAP,
        )
        print(f"    {h}: sticky={sv:+.4f} pulled={pv:+.4f} -> H22 prediction (sticky<pulled) "
              f"{'HOLDS' if prediction_holds else 'FAILS'} | "
              f"diff(sticky-pulled)={boot.point_estimate:+.4f} 95% CI=[{boot.ci_low:+.4f}, {boot.ci_high:+.4f}] "
              f"p={boot.p_value:.4f} {'SIGNIFICANT' if boot.significant_at_05 else 'not significant'}",
              flush=True)
        per_horizon[h] = {
            "sticky_mean": sv, "pulled_mean": pv, "prediction_holds": prediction_holds,
            "diff": boot.point_estimate, "p": boot.p_value, "significant": boot.significant_at_05,
        }
    print(flush=True)
    return {"file": path.name, "horizons": per_horizon}


def main():
    targets = [
        DATA_DIR / "glbx-mdp3-mnq-mbo-2020-01-02.dbn.zst",
        DATA_DIR / "glbx-mdp3-mnq-mbo-2020-03-13.dbn.zst",
    ]
    for path in targets:
        if not path.exists():
            print(f"SKIP (missing): {path}")
            continue
        run(path)


if __name__ == "__main__":
    main()
