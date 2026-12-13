"""Runs the pre-registered idea #11 test
(reports/PHASE5_H11_VERIFIED_STICKINESS_PREREGISTRATION.md): among
promotions that become "verified" (absorb >= 5 contracts net of
cancellation, the earliest causally-confirmable instant, not a fixed
post-hoc window), is the forward price response measured FROM THE
VERIFICATION INSTANT more reversionary than the unconditional baseline
(all classified promotions, sticky+pulled+ambiguous pooled) measured
from THEIR promotion instant? Also reports, as a diagnostic only (no
pass/fail bar), the paired t0-vs-t_v "cost of waiting" comparison
within the verified cohort itself.

Reuses QueuePromotionClassifier unchanged (same 2s window,
sticky_ratio=1.0 as every prior test this cycle) plus its new opt-in
`verification_threshold` parameter. 2020 data only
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
VERIFICATION_THRESHOLD = 5  # pre-registered, not fit to any observed distribution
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
    clf = QueuePromotionClassifier(
        dominant,
        classification_window_ns=CLASSIFICATION_WINDOW_NS,
        sticky_ratio=STICKY_RATIO,
        verification_threshold=VERIFICATION_THRESHOLD,
    )

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event, on_before_mutation=clf.on_before_mutation)
        clf.on_event(builder, event)
        n += 1
        if n >= max_events:
            break
    clf.flush()

    n_verified = len(clf.verified.completed)
    baseline_pool = clf.sticky.completed + clf.pulled.completed + clf.ambiguous.completed
    n_baseline = len(baseline_pool)
    n_verified_and_sticky = sum(
        1 for tp in clf.classified if tp.verified_at_ts is not None and tp.classification == "sticky"
    )
    print(f"  events={n} classified={len(clf.classified)} verified={n_verified} "
          f"(of which eventually classified 'sticky': {n_verified_and_sticky}) baseline_pool={n_baseline}", flush=True)

    result = {"file": path.name, "n_verified": n_verified, "n_baseline": n_baseline, "horizons": {}}

    verified_counts = count_by_horizon(clf.verified.completed, clf.verified.horizons_ns)
    verified_means = mean_by_horizon(clf.verified.completed, clf.verified.horizons_ns)
    baseline_counts = count_by_horizon(baseline_pool, clf.sticky.horizons_ns)
    baseline_means = mean_by_horizon(baseline_pool, clf.sticky.horizons_ns)

    for label in HORIZONS:
        vc, bc = verified_counts[label], baseline_counts[label]
        vm, bm = verified_means[label], baseline_means[label]
        print(f"  [{label}] H11 primary: verified(from t_v) n={vc} mean={vm} | "
              f"baseline(from t_0) n={bc} mean={bm}", flush=True)
        if vc < 2 or bc < 2:
            print(f"    -> insufficient resolved observations for significance test, skipping", flush=True)
            result["horizons"][label] = {"verified_n": vc, "baseline_n": bc, "verified_mean": vm, "baseline_mean": bm}
            continue
        verified_vals = ordered_values_for_horizon(clf.verified.completed, label)
        baseline_vals = ordered_values_for_horizon(baseline_pool, label)
        boot = block_bootstrap_difference(
            verified_vals, baseline_vals,
            block_size_a=BOOTSTRAP_BLOCK_SIZE, block_size_b=BOOTSTRAP_BLOCK_SIZE,
            n_bootstrap=N_BOOTSTRAP,
        )
        tag = "SIGNIFICANT" if boot.significant_at_05 else "not significant"
        print(f"    diff(verified-baseline)={boot.point_estimate:+.5f} "
              f"95% CI=[{boot.ci_low:+.5f}, {boot.ci_high:+.5f}] p={boot.p_value:.4f} {tag}", flush=True)
        result["horizons"][label] = {
            "verified_n": vc, "baseline_n": bc, "verified_mean": vm, "baseline_mean": bm,
            "diff": boot.point_estimate, "p": boot.p_value,
            "ci_low": boot.ci_low, "ci_high": boot.ci_high,
        }

    # Diagnostic only (no pass/fail bar, per pre-registration Sec. 2): the
    # SAME verified-cohort promotions, anchored at t_0 (promotion instant)
    # instead of t_v (verification instant) -- isolates the "cost of
    # waiting" by direct paired comparison (same promotions, same order,
    # different timestamp anchor).
    vfp_counts = count_by_horizon(clf.verified_from_promotion.completed, clf.verified_from_promotion.horizons_ns)
    vfp_means = mean_by_horizon(clf.verified_from_promotion.completed, clf.verified_from_promotion.horizons_ns)
    print("  diagnostic (cost of waiting): verified cohort, t_0 vs t_v", flush=True)
    result["diagnostic"] = {}
    for label in HORIZONS:
        t0n, t0m = vfp_counts[label], vfp_means[label]
        tvn, tvm = verified_counts[label], verified_means[label]
        print(f"    [{label}] from t_0: n={t0n} mean={t0m} | from t_v: n={tvn} mean={tvm}", flush=True)
        result["diagnostic"][label] = {"t0_n": t0n, "t0_mean": t0m, "tv_n": tvn, "tv_mean": tvm}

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
