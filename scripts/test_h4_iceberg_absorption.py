"""Runs the pre-registered idea #4 test
(reports/PHASE5_H4_ICEBERG_ABSORPTION_PREREGISTRATION.md): does a
price level absorbing far more volume than its displayed size
("iceberg-like", ratio = cumulative_fill / max_displayed_size >= 3.0,
with cumulative_fill >= 10 contracts) show a more continuation-like
forward price response once it finally gives way, compared to a
non-iceberg level (ratio < 3.0, same minimum volume)? Uses the new
IcebergAbsorptionDetector, which tracks a level's entire tenure as
best price (not a fixed post-promotion window). 2020 data only
(discovery/falsification, RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol, iter_canonical_events
from engine.book_builder import BookBuilder
from engine.features.iceberg_absorption import IcebergAbsorptionDetector
from engine.features.markout import count_by_horizon, mean_by_horizon
from engine.features.significance import block_bootstrap_difference, ordered_values_for_horizon

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

RATIO_THRESHOLD = 3.0
MIN_CUMULATIVE_FILL = 10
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
    det = IcebergAbsorptionDetector(dominant, ratio_threshold=RATIO_THRESHOLD, min_cumulative_fill=MIN_CUMULATIVE_FILL)

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event, on_before_mutation=det.on_before_mutation)
        det.on_event(builder, event)
        n += 1
        if n >= max_events:
            break
    det.flush()

    n_iceberg, n_nonicebrg = det.n_iceberg, det.n_non_iceberg
    n_excluded = det.n_excluded_low_volume
    n_total = len(det.completed_episodes)
    print(f"  events={n} episodes_completed={n_total} iceberg={n_iceberg} "
          f"non_iceberg={n_nonicebrg} excluded_low_volume={n_excluded}", flush=True)

    # Diagnostic (no pass/fail bar): duration and fill-volume distributions
    if n_iceberg and n_nonicebrg:
        iceberg_eps = [ep for ep in det.completed_episodes if ep.classification == "iceberg"]
        nonicebrg_eps = [ep for ep in det.completed_episodes if ep.classification == "non_iceberg"]
        mean_dur_ice = sum(ep.duration_ns for ep in iceberg_eps) / len(iceberg_eps) / 1e9
        mean_dur_non = sum(ep.duration_ns for ep in nonicebrg_eps) / len(nonicebrg_eps) / 1e9
        mean_fill_ice = sum(ep.cumulative_fill_volume for ep in iceberg_eps) / len(iceberg_eps)
        mean_fill_non = sum(ep.cumulative_fill_volume for ep in nonicebrg_eps) / len(nonicebrg_eps)
        print(f"  diagnostic: mean duration iceberg={mean_dur_ice:.3f}s non_iceberg={mean_dur_non:.3f}s | "
              f"mean cumulative_fill iceberg={mean_fill_ice:.2f} non_iceberg={mean_fill_non:.2f}", flush=True)

    result = {"file": path.name, "n_iceberg": n_iceberg, "n_non_iceberg": n_nonicebrg,
              "n_excluded_low_volume": n_excluded, "horizons": {}}

    iceberg_counts = count_by_horizon(det.iceberg.completed, det.iceberg.horizons_ns)
    iceberg_means = mean_by_horizon(det.iceberg.completed, det.iceberg.horizons_ns)
    nonicebrg_counts = count_by_horizon(det.non_iceberg.completed, det.non_iceberg.horizons_ns)
    nonicebrg_means = mean_by_horizon(det.non_iceberg.completed, det.non_iceberg.horizons_ns)

    for label in HORIZONS:
        ic, nc = iceberg_counts[label], nonicebrg_counts[label]
        im, nm = iceberg_means[label], nonicebrg_means[label]
        print(f"  [{label}] iceberg: n={ic} mean={im} | non_iceberg: n={nc} mean={nm}", flush=True)
        if ic < 2 or nc < 2:
            print(f"    -> insufficient resolved observations for significance test, skipping", flush=True)
            result["horizons"][label] = {"iceberg_n": ic, "non_iceberg_n": nc, "iceberg_mean": im, "non_iceberg_mean": nm}
            continue
        iceberg_vals = ordered_values_for_horizon(det.iceberg.completed, label)
        nonicebrg_vals = ordered_values_for_horizon(det.non_iceberg.completed, label)
        boot = block_bootstrap_difference(
            iceberg_vals, nonicebrg_vals,
            block_size_a=BOOTSTRAP_BLOCK_SIZE, block_size_b=BOOTSTRAP_BLOCK_SIZE,
            n_bootstrap=N_BOOTSTRAP,
        )
        tag = "SIGNIFICANT" if boot.significant_at_05 else "not significant"
        print(f"    diff(iceberg-non_iceberg)={boot.point_estimate:+.5f} "
              f"95% CI=[{boot.ci_low:+.5f}, {boot.ci_high:+.5f}] p={boot.p_value:.4f} {tag}", flush=True)
        result["horizons"][label] = {
            "iceberg_n": ic, "non_iceberg_n": nc, "iceberg_mean": im, "non_iceberg_mean": nm,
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
