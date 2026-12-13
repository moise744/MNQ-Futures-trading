"""Runs the pre-registered idea #8 (infrastructure) + idea #10
(hypothesis) test
(reports/PHASE3_H8_H10_PASSIVE_FILL_SIMULATOR_PREREGISTRATION.md):

Idea #8 (no pass/fail bar -- infrastructure characterization): for a
hypothetical passive order joining the back of the queue at every
promotion, report fill rate, time-to-fill, post-fill markout, and
missed-fill markout, under both optimistic and pessimistic
cancel-provenance bounds.

Idea #10 (scored hypothesis): does same-side book imbalance at join
time predict fill probability and post-fill markout quality?
Favorable (thick same-side, >=0.65) predicted to show LOWER fill rate
but BETTER post-fill markout among fills than unfavorable (<=0.35).

2020 data only (discovery/falsification, RESEARCH_RULES.md 0.20).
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
from engine.features.significance import block_bootstrap_difference, ordered_values_for_horizon

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

MAX_TRACKING_NS = 30_000_000_000  # 30s, pre-registered
FAVORABLE_THRESHOLD = 0.65
UNFAVORABLE_THRESHOLD = 0.35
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
    sim = PassiveFillSimulator(
        dominant, max_tracking_ns=MAX_TRACKING_NS,
        imbalance_favorable_threshold=FAVORABLE_THRESHOLD,
        imbalance_unfavorable_threshold=UNFAVORABLE_THRESHOLD,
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
    print(f"  events={n} total_simulated_joins={n_total}", flush=True)
    print("  -- IDEA #8: descriptive fill-quality report (no pass/fail bar) --", flush=True)

    result = {"file": path.name, "n_total": n_total, "bounds": {}}

    for bound in ("optimistic", "pessimistic"):
        filled_tracker = getattr(sim, f"filled_{bound}")
        missed_tracker = getattr(sim, f"missed_{bound}")
        n_filled = getattr(sim, f"n_filled_{bound}")
        n_missed = getattr(sim, f"n_missed_{bound}")
        fill_rate = n_filled / n_total if n_total else None
        fill_times = [
            o.fill_ts_optimistic - o.joined_at_ts if bound == "optimistic" else o.fill_ts_pessimistic - o.joined_at_ts
            for o in sim.completed
            if (o.outcome_optimistic if bound == "optimistic" else o.outcome_pessimistic) == "filled"
        ]
        median_ttf_ms = statistics.median(fill_times) / 1e6 if fill_times else None
        filled_curve = mean_by_horizon(filled_tracker.completed, filled_tracker.horizons_ns)
        missed_curve = mean_by_horizon(missed_tracker.completed, missed_tracker.horizons_ns)
        filled_n = count_by_horizon(filled_tracker.completed, filled_tracker.horizons_ns)
        missed_n = count_by_horizon(missed_tracker.completed, missed_tracker.horizons_ns)
        print(f"  [{bound}] filled={n_filled} missed={n_missed} fill_rate={fill_rate} "
              f"median_time_to_fill_ms={median_ttf_ms}", flush=True)
        print(f"    filled post-fill markout: {filled_curve} (n={filled_n})", flush=True)
        print(f"    missed 'what-would-have-happened' markout: {missed_curve} (n={missed_n})", flush=True)
        result["bounds"][bound] = {
            "n_filled": n_filled, "n_missed": n_missed, "fill_rate": fill_rate,
            "median_ttf_ms": median_ttf_ms, "filled_curve": filled_curve, "missed_curve": missed_curve,
        }

    print("  -- IDEA #10: imbalance-conditioned fill quality (scored hypothesis) --", flush=True)
    favorable = [o for o in sim.completed if o.join_imbalance >= FAVORABLE_THRESHOLD]
    unfavorable = [o for o in sim.completed if o.join_imbalance <= UNFAVORABLE_THRESHOLD]
    print(f"  n_favorable={len(favorable)} n_unfavorable={len(unfavorable)} "
          f"n_excluded_middle={n_total - len(favorable) - len(unfavorable)}", flush=True)
    result["n_favorable"] = len(favorable)
    result["n_unfavorable"] = len(unfavorable)
    result["h10"] = {}

    for bound in ("optimistic", "pessimistic"):
        fav_filled = sum(1 for o in favorable if getattr(o, f"outcome_{bound}") == "filled")
        unfav_filled = sum(1 for o in unfavorable if getattr(o, f"outcome_{bound}") == "filled")
        fav_rate = fav_filled / len(favorable) if favorable else None
        unfav_rate = unfav_filled / len(unfavorable) if unfavorable else None
        print(f"  [{bound}] fill_rate favorable={fav_rate} ({fav_filled}/{len(favorable)}) "
              f"unfavorable={unfav_rate} ({unfav_filled}/{len(unfavorable)})", flush=True)
        result["h10"][bound] = {"fav_fill_rate": fav_rate, "unfav_fill_rate": unfav_rate, "horizons": {}}

        # post-fill markout comparison among filled orders only, using the
        # dedicated favorable/unfavorable trackers (engine-level tagging --
        # see PassiveFillSimulator's imbalance_favorable/unfavorable_threshold)
        fav_tracker = getattr(sim, f"filled_favorable_{bound}")
        unfav_tracker = getattr(sim, f"filled_unfavorable_{bound}")
        fav_counts = count_by_horizon(fav_tracker.completed, fav_tracker.horizons_ns)
        unfav_counts = count_by_horizon(unfav_tracker.completed, unfav_tracker.horizons_ns)
        fav_means = mean_by_horizon(fav_tracker.completed, fav_tracker.horizons_ns)
        unfav_means = mean_by_horizon(unfav_tracker.completed, unfav_tracker.horizons_ns)
        for label in HORIZONS:
            fn, un = fav_counts[label], unfav_counts[label]
            fm, um = fav_means[label], unfav_means[label]
            print(f"    [{bound}][{label}] favorable(filled): n={fn} mean={fm} | "
                  f"unfavorable(filled): n={un} mean={um}", flush=True)
            if fn < 2 or un < 2:
                print(f"      -> insufficient resolved observations, skipping significance test", flush=True)
                result["h10"][bound]["horizons"][label] = {"fav_n": fn, "unfav_n": un, "fav_mean": fm, "unfav_mean": um}
                continue
            fav_vals = ordered_values_for_horizon(fav_tracker.completed, label)
            unfav_vals = ordered_values_for_horizon(unfav_tracker.completed, label)
            boot = block_bootstrap_difference(
                fav_vals, unfav_vals, block_size_a=BOOTSTRAP_BLOCK_SIZE, block_size_b=BOOTSTRAP_BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP,
            )
            tag = "SIGNIFICANT" if boot.significant_at_05 else "not significant"
            print(f"      diff(favorable-unfavorable)={boot.point_estimate:+.5f} "
                  f"95% CI=[{boot.ci_low:+.5f}, {boot.ci_high:+.5f}] p={boot.p_value:.4f} {tag}", flush=True)
            result["h10"][bound]["horizons"][label] = {
                "fav_n": fn, "unfav_n": un, "fav_mean": fm, "unfav_mean": um,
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
