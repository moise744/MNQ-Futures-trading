"""Runs the pre-registered H16/Q28 cost-viability test
(reports/PHASE4_H16_COST_VIABILITY_PREREGISTRATION.md): does the
already-measured filled-order passive-fill markout
(engine.features.passive_fill.PassiveFillSimulator, idea #8's
unconditional every-promotion configuration, unchanged) clear a
sensitivity range of illustrative round-trip transaction costs
(LOW=$1.00/0.5pt, MEDIUM=$2.00/1.0pt, HIGH=$4.00/2.0pt -- NOT a
verified Earn2Trade schedule, a sensitivity tool only)?

Reuses block_bootstrap_mean's existing null_value parameter -- no new
statistical machinery. 2020 data only (discovery/falsification,
RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol, iter_canonical_events
from engine.book_builder import BookBuilder
from engine.features.passive_fill import PassiveFillSimulator
from engine.features.significance import block_bootstrap_mean, ordered_values_for_horizon

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

MAX_TRACKING_NS = 30_000_000_000  # 30s, unchanged from session 20
BOOTSTRAP_BLOCK_SIZE = 15
N_BOOTSTRAP = 2000
HORIZONS = ["100ms", "500ms", "1s", "5s", "30s"]

# Illustrative sensitivity levels ONLY -- NOT a verified Earn2Trade/Rithmic
# schedule (config/project_config.yaml's costs: section is intentionally
# blank pending confirmation, per RESEARCH_RULES.md 0.8). MNQ point value = $2.00
# (established fact, not an assumption).
COST_LEVELS_POINTS = {"LOW ($1.00 RT)": 0.50, "MEDIUM ($2.00 RT)": 1.00, "HIGH ($4.00 RT)": 2.00}


def run(path: Path, max_events: int = 300_000) -> dict:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    outright_volumes = {iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")}
    dominant = max(outright_volumes, key=outright_volumes.get)
    print(f"{path.name}: dominant outright = {raw_symbols[dominant]}", flush=True)

    builder = BookBuilder(strict=False)
    sim = PassiveFillSimulator(dominant, max_tracking_ns=MAX_TRACKING_NS)

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event, on_before_mutation=sim.on_before_mutation)
        sim.on_event(builder, event)
        n += 1
        if n >= max_events:
            break
    sim.flush()

    print(f"  events={n} total_simulated_joins={len(sim.completed)}", flush=True)
    result = {"file": path.name, "bounds": {}}

    for bound in ("optimistic", "pessimistic"):
        filled_tracker = getattr(sim, f"filled_{bound}")
        n_filled = getattr(sim, f"n_filled_{bound}")
        print(f"  [{bound}] filled={n_filled}", flush=True)
        result["bounds"][bound] = {"n_filled": n_filled, "horizons": {}}
        for label in HORIZONS:
            vals = ordered_values_for_horizon(filled_tracker.completed, label)
            if len(vals) < 2:
                print(f"    [{label}] insufficient data (n={len(vals)})", flush=True)
                continue
            mean_val = sum(vals) / len(vals)
            print(f"    [{label}] n={len(vals)} mean_markout={mean_val:+.4f} points "
                  f"(${mean_val * 2.0:+.2f}/contract)", flush=True)
            result["bounds"][bound]["horizons"][label] = {"n": len(vals), "mean": mean_val, "cost_tests": {}}
            for cost_label, cost_points in COST_LEVELS_POINTS.items():
                boot = block_bootstrap_mean(
                    vals, block_size=BOOTSTRAP_BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, null_value=cost_points,
                )
                clears = mean_val > cost_points and boot.significant_at_05
                tag = "CLEARS (significant)" if clears else ("below cost" if mean_val <= cost_points else "above but not significant")
                print(f"      vs {cost_label} ({cost_points:+.2f}pt): diff={mean_val - cost_points:+.4f} "
                      f"p={boot.p_value:.4f} -> {tag}", flush=True)
                result["bounds"][bound]["horizons"][label]["cost_tests"][cost_label] = {
                    "cost_points": cost_points, "diff": mean_val - cost_points, "p": boot.p_value, "clears": clears,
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

    print("\n" + "=" * 70)
    print("HEADLINE: how many (day, bound, horizon) combinations clear each cost level?")
    print("=" * 70)
    for cost_label in COST_LEVELS_POINTS:
        total = 0
        clears = 0
        for r in results:
            for bound_data in r.get("bounds", {}).values():
                for h_data in bound_data.get("horizons", {}).values():
                    total += 1
                    if h_data["cost_tests"][cost_label]["clears"]:
                        clears += 1
        print(f"  {cost_label}: {clears} / {total} combinations clear costs")


if __name__ == "__main__":
    main()
