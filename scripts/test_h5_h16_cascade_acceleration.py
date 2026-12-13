"""Runs the pre-registered ideas #5/#16 test
(reports/PHASE5_H5_H16_CASCADE_ACCELERATION_PREREGISTRATION.md):
compares the acceleration-conditioned price-response curve
(engine.features.flow_persistence.AccelerationConditionedResponse)
against the unconditional R(h) baseline (engine.features.regime.
PriceResponseEstimator) -- the same structure as idea #18's own test
(scripts/test_h18_flow_persistence.py), substituting an
"accelerating relative to a longer baseline" condition for #18's
plain single-window persistence threshold. 2020 data only
(discovery/falsification, RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol, iter_canonical_events
from engine.book_builder import BookBuilder
from engine.features.flow_persistence import AccelerationConditionedResponse
from engine.features.markout import count_by_horizon
from engine.features.regime import PriceResponseEstimator
from engine.features.significance import block_bootstrap_difference, ordered_values_for_horizon

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

SHORT_WINDOW_NS = 5_000_000_000   # 5s, pre-registered
LONG_WINDOW_NS = 30_000_000_000   # 30s, pre-registered
SHORT_THRESHOLD = 0.5             # matches idea #18's own threshold
ACCELERATION_MARGIN = 0.15
MIN_WINDOW_VOLUME = 20            # matches idea #18's own floor
BOOTSTRAP_BLOCK_SIZE = 15
N_BOOTSTRAP = 2000


def run(path: Path, max_events: int = 300_000) -> dict:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    outright_volumes = {iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")}
    dominant = max(outright_volumes, key=outright_volumes.get)
    print(f"{path.name}: dominant outright = {raw_symbols[dominant]}", flush=True)

    builder = BookBuilder(strict=False)
    unconditional = PriceResponseEstimator(dominant)
    accelerating = AccelerationConditionedResponse(
        dominant,
        short_window_ns=SHORT_WINDOW_NS,
        long_window_ns=LONG_WINDOW_NS,
        short_threshold=SHORT_THRESHOLD,
        acceleration_margin=ACCELERATION_MARGIN,
        min_window_volume=MIN_WINDOW_VOLUME,
    )

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event)
        unconditional.on_event(builder, event)
        accelerating.on_event(builder, event)
        n += 1
        if n >= max_events:
            break
    unconditional.flush()
    accelerating.flush()

    u = unconditional.curve()
    a = accelerating.curve()
    u_n = count_by_horizon(unconditional._tracker.completed, unconditional._tracker.horizons_ns)
    a_n = count_by_horizon(accelerating._tracker.completed, accelerating._tracker.horizons_ns)

    print(f"  events={n}", flush=True)
    print(f"  UNCONDITIONAL R(h) (total fills tracked={unconditional.n_observations}): {u}", flush=True)
    print(f"  ACCELERATION-CONDITIONED R(h) (total fills tracked={accelerating.n_observations}, "
          f"{accelerating.n_accelerating_flagged} accelerating trades seen): {a}", flush=True)

    result = {"file": path.name, "n_accelerating": accelerating.n_accelerating_flagged, "horizons": {}}

    if accelerating.n_accelerating_flagged < 2:
        print("  UNTESTABLE: too few accelerating observations for a significance test", flush=True)
        result["untestable"] = True
        return result

    print("  per-horizon comparison (accelerating vs unconditional), with block-bootstrap significance:", flush=True)
    for label in u:
        uv, av = u.get(label), a.get(label)
        if uv is None or av is None:
            print(f"    {label}: insufficient data", flush=True)
            continue
        an, un = a_n[label], u_n[label]
        if an < 2 or un < 2:
            print(f"    {label}: insufficient resolved observations (accel n={an}, uncond n={un})", flush=True)
            result["horizons"][label] = {"accel_n": an, "uncond_n": un, "accel_mean": av, "uncond_mean": uv}
            continue
        a_vals = ordered_values_for_horizon(accelerating._tracker.completed, label)
        u_vals = ordered_values_for_horizon(unconditional._tracker.completed, label)
        boot = block_bootstrap_difference(
            a_vals, u_vals, block_size_a=BOOTSTRAP_BLOCK_SIZE, block_size_b=BOOTSTRAP_BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP,
        )
        tag = "SIGNIFICANT" if boot.significant_at_05 else "not significant"
        print(f"    {label}: unconditional={uv:+.4f} (n={un}) accelerating={av:+.4f} (n={an}) "
              f"diff={boot.point_estimate:+.4f} 95% CI=[{boot.ci_low:+.4f}, {boot.ci_high:+.4f}] "
              f"p={boot.p_value:.4f} {tag}", flush=True)
        result["horizons"][label] = {
            "accel_n": an, "uncond_n": un, "accel_mean": av, "uncond_mean": uv,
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
