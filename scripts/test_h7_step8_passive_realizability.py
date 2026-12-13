"""Runs the pre-registered idea #7 Phase 5 Step 8 test
(reports/PHASE5_H7_STEP8_PASSIVE_REALIZABILITY_PREREGISTRATION.md):
restricts PassiveFillSimulator's joins to round-number price levels
only (is_round_number, increment=10.0 -- the same pre-registered
convention as H7a/b/c), and reports fill rate and the filled-vs-missed
markout gap, for direct comparison against session 20's already-
published unconditional baseline
(reports/PHASE3_H8_H10_PASSIVE_FILL_SIMULATOR_RESULTS.md). No new
engine logic beyond one general-purpose opt-in `price_filter`
parameter on the already-tested PassiveFillSimulator. 2020 data only
(discovery/falsification, RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol, iter_canonical_events
from engine.book_builder import BookBuilder
from engine.features.markout import count_by_horizon, mean_by_horizon
from engine.features.passive_fill import PassiveFillSimulator
from engine.features.queue_promotion import is_round_number

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

MAX_TRACKING_NS = 30_000_000_000  # 30s, unchanged from session 20
ROUND_INCREMENT = 10.0  # unchanged from idea #7's original convention
HORIZONS = ["100ms", "500ms", "1s", "5s", "30s"]

# Session 20's already-published unconditional baseline (reports/PHASE3_H8_H10_
# PASSIVE_FILL_SIMULATOR_RESULTS.md), reused for direct comparison, not recomputed.
UNCONDITIONAL_FILL_RATE = {
    "glbx-mdp3-mnq-mbo-2020-01-02.dbn.zst": {"optimistic": 0.06996185999922949, "pessimistic": 0.03313171784104481},
    "glbx-mdp3-mnq-mbo-2020-03-13.dbn.zst": {"optimistic": 0.0167644726407613, "pessimistic": 0.012180808881839809},
    "glbx-mdp3-mnq-mbo-2020-06-15.dbn.zst": {"optimistic": 0.0847922379244885, "pessimistic": 0.04679543194624401},
    "glbx-mdp3-mnq-mbo-2020-03-20.dbn.zst": {"optimistic": 0.0389667846447046, "pessimistic": 0.025541110808603322},
}


def run(path: Path, max_events: int = 300_000) -> dict:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    outright_volumes = {iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")}
    dominant = max(outright_volumes, key=outright_volumes.get)
    print(f"{path.name}: dominant outright = {raw_symbols[dominant]}", flush=True)

    builder = BookBuilder(strict=False)
    sim = PassiveFillSimulator(
        dominant, max_tracking_ns=MAX_TRACKING_NS,
        price_filter=lambda p: is_round_number(p, ROUND_INCREMENT),
    )

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event, on_before_mutation=sim.on_before_mutation)
        sim.on_event(builder, event)
        n += 1
        if n >= max_events:
            break
    sim.flush()

    n_total = len(sim.completed)
    print(f"  events={n} round_number_simulated_joins={n_total}", flush=True)

    result = {"file": path.name, "n_total": n_total, "bounds": {}}

    for bound in ("optimistic", "pessimistic"):
        filled_tracker = getattr(sim, f"filled_{bound}")
        missed_tracker = getattr(sim, f"missed_{bound}")
        n_filled = getattr(sim, f"n_filled_{bound}")
        n_missed = getattr(sim, f"n_missed_{bound}")
        fill_rate = n_filled / n_total if n_total else None
        uncond_rate = UNCONDITIONAL_FILL_RATE.get(path.name, {}).get(bound)
        fill_times = [
            (o.fill_ts_optimistic if bound == "optimistic" else o.fill_ts_pessimistic) - o.joined_at_ts
            for o in sim.completed
            if (o.outcome_optimistic if bound == "optimistic" else o.outcome_pessimistic) == "filled"
        ]
        median_ttf_ms = statistics.median(fill_times) / 1e6 if fill_times else None
        filled_curve = mean_by_horizon(filled_tracker.completed, filled_tracker.horizons_ns)
        missed_curve = mean_by_horizon(missed_tracker.completed, missed_tracker.horizons_ns)
        filled_n = count_by_horizon(filled_tracker.completed, filled_tracker.horizons_ns)
        missed_n = count_by_horizon(missed_tracker.completed, missed_tracker.horizons_ns)
        print(f"  [{bound}] filled={n_filled} missed={n_missed} round_fill_rate={fill_rate} "
              f"(unconditional baseline={uncond_rate}) median_time_to_fill_ms={median_ttf_ms}", flush=True)
        print(f"    filled post-fill markout: {filled_curve} (n={filled_n})", flush=True)
        print(f"    missed 'what-would-have-happened' markout: {missed_curve} (n={missed_n})", flush=True)
        result["bounds"][bound] = {
            "n_filled": n_filled, "n_missed": n_missed, "fill_rate": fill_rate,
            "unconditional_baseline_fill_rate": uncond_rate,
            "median_ttf_ms": median_ttf_ms, "filled_curve": filled_curve, "missed_curve": missed_curve,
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
