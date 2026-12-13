"""Runs the pre-registered Phase 5 Step 8 test
(reports/PHASE5_H1_POST_TOUCH_STEP8_PREREGISTRATION.md): does the
post-touch replenishment candidate (fade the aggressor once a touched
thick level's post-touch order flow is confirmed cancellation-dominant)
survive being converted into a realizable passive entry?

Wires engine.features.thin_book_impact.ThinBookImpactClassifier's
on_thick_pulled callback to engine.features.passive_fill.
PassiveFillSimulator's request_join() (auto_join=False) -- both new,
additive, backward-compatible hooks added this session. No other
tooling changes. Same seven currently-usable 2020 days for this
mechanism (discovery/falsification only, RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol, iter_canonical_events
from engine.book_builder import BookBuilder
from engine.features.markout import count_by_horizon, mean_by_horizon
from engine.features.passive_fill import PassiveFillSimulator
from engine.features.significance import block_bootstrap_mean, ordered_values_for_horizon
from engine.features.thin_book_impact import ThinBookImpactClassifier

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

THIN_THRESHOLD = 5
THICK_THRESHOLD = 15
TRADE_SIZE_FILTER = 1
POST_TOUCH_WINDOW_NS = 2_000_000_000  # 2s, unchanged
MAX_TRACKING_NS = 30_000_000_000  # 30s, unchanged from every prior PassiveFillSimulator use
BOOTSTRAP_BLOCK_SIZE = 15
N_BOOTSTRAP = 2000
HORIZONS = ["100ms", "500ms", "1s", "5s", "30s"]
# reused unchanged from reports/PHASE4_H16_COST_VIABILITY_PREREGISTRATION.md
COST_LEVELS_POINTS = {"LOW ($1.00 RT)": 0.50, "MEDIUM ($2.00 RT)": 1.00, "HIGH ($4.00 RT)": 2.00}

DAYS = [
    "glbx-mdp3-mnq-mbo-2020-01-02.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-04-01.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-05-01.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-08-03.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-09-01.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-10-01.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-12-01.dbn.zst",
]


def run(path: Path, max_events: int = 300_000) -> dict:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    outright_volumes = {iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")}
    dominant = max(outright_volumes, key=outright_volumes.get)
    print(f"{path.name}: dominant outright = {raw_symbols[dominant]}", flush=True)

    builder = BookBuilder(strict=False)
    sim = PassiveFillSimulator(dominant, max_tracking_ns=MAX_TRACKING_NS, auto_join=False)
    n_blocked = [0]  # mutable cell for the closure

    def on_pulled(tt, now):
        joined = sim.request_join(builder, tt.side, ts_event=now)
        if not joined:
            n_blocked[0] += 1  # single-slot-style: a signal fired while our side was already occupied

    clf = ThinBookImpactClassifier(
        dominant, thin_threshold=THIN_THRESHOLD, thick_threshold=THICK_THRESHOLD, trade_size_filter=TRADE_SIZE_FILTER,
        post_touch_window_ns=POST_TOUCH_WINDOW_NS, on_thick_pulled=on_pulled,
    )

    n = 0
    for event in iter_canonical_events(path):
        # sim's on_before_mutation must see the event before clf mutates
        # book state further -- both read the same book_builder, order
        # matters only in that clf's on_event (which can call
        # request_join) must run AFTER the book has this event's
        # mutations applied, matching every other combined-tool script
        # this cycle's convention (apply once, both classifiers observe).
        builder.apply_event(event, on_before_mutation=lambda bb, m: (sim.on_before_mutation(bb, m), clf.on_before_mutation(bb, m)))
        clf.on_event(builder, event)
        sim.on_event(builder, event)
        n += 1
        if n >= max_events:
            break
    clf.flush()
    sim.flush()

    print(f"  events={n} n_thick_pulled={clf.n_thick_pulled} n_blocked_by_occupancy={n_blocked[0]} "
          f"n_filled_optimistic={sim.n_filled_optimistic} n_missed_optimistic={sim.n_missed_optimistic} "
          f"n_filled_pessimistic={sim.n_filled_pessimistic} n_missed_pessimistic={sim.n_missed_pessimistic}", flush=True)

    result = {
        "file": path.name, "n_thick_pulled": clf.n_thick_pulled, "n_blocked": n_blocked[0],
        "n_filled_optimistic": sim.n_filled_optimistic, "n_missed_optimistic": sim.n_missed_optimistic,
        "n_filled_pessimistic": sim.n_filled_pessimistic, "n_missed_pessimistic": sim.n_missed_pessimistic,
        "bounds": {},
    }

    for bound in ("optimistic", "pessimistic"):
        filled_tracker = getattr(sim, f"filled_{bound}")
        missed_tracker = getattr(sim, f"missed_{bound}")
        n_filled = getattr(sim, f"n_filled_{bound}")
        n_missed = getattr(sim, f"n_missed_{bound}")
        result["bounds"][bound] = {"n_filled": n_filled, "n_missed": n_missed, "horizons": {}}
        if n_filled < 2:
            print(f"  [{bound}] UNTESTABLE: n_filled={n_filled} < 2", flush=True)
            continue
        filled_means = mean_by_horizon(filled_tracker.completed, filled_tracker.horizons_ns)
        filled_counts = count_by_horizon(filled_tracker.completed, filled_tracker.horizons_ns)
        missed_means = mean_by_horizon(missed_tracker.completed, missed_tracker.horizons_ns) if n_missed >= 1 else {}
        for label in HORIZONS:
            fn, fm = filled_counts[label], filled_means[label]
            mm = missed_means.get(label) if missed_means else None
            print(f"  [{bound}][{label}] filled: n={fn} mean={fm} | missed_mean={mm}", flush=True)
            entry = {"filled_n": fn, "filled_mean": fm, "missed_mean": mm}
            if fn >= 2 and fm is not None:
                vals = ordered_values_for_horizon(filled_tracker.completed, label)
                zero_boot = block_bootstrap_mean(vals, block_size=BOOTSTRAP_BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, null_value=0.0)
                entry["vs_zero_p"] = zero_boot.p_value
                entry["vs_zero_significant_positive"] = fm > 0 and zero_boot.significant_at_05
                entry["cost_tests"] = {}
                for cost_label, cost_points in COST_LEVELS_POINTS.items():
                    boot = block_bootstrap_mean(vals, block_size=BOOTSTRAP_BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, null_value=cost_points)
                    clears = fm > cost_points and boot.significant_at_05
                    entry["cost_tests"][cost_label] = {"diff": fm - cost_points, "p": boot.p_value, "clears": clears}
                print(f"    vs zero: p={zero_boot.p_value:.4f} "
                      f"{'SIGNIFICANT positive' if entry['vs_zero_significant_positive'] else 'not sig. positive'}", flush=True)
                for cost_label, ct in entry["cost_tests"].items():
                    tag = "CLEARS" if ct["clears"] else "does not clear"
                    print(f"    vs {cost_label}: diff={ct['diff']:+.4f} p={ct['p']:.4f} -> {tag}", flush=True)
            result["bounds"][bound]["horizons"][label] = entry

    print(flush=True)
    return result


def main():
    results = []
    for name in DAYS:
        path = DATA_DIR / name
        if not path.exists():
            print(f"SKIP (missing): {path}")
            continue
        results.append(run(path))

    print("=" * 70)
    print("SUMMARY across all seven days")
    print("=" * 70)
    for r in results:
        print(r)

    print("\n" + "=" * 70)
    print("HEADLINE: fill rate and cost-clearing across days/bounds")
    print("=" * 70)
    for bound in ("optimistic", "pessimistic"):
        total_signals = sum(r["n_thick_pulled"] for r in results)
        total_filled = sum(r[f"n_filled_{bound}"] for r in results)
        total_missed = sum(r[f"n_missed_{bound}"] for r in results)
        print(f"[{bound}] total pulled signals={total_signals} filled={total_filled} missed={total_missed} "
              f"fill_rate={total_filled / max(total_filled + total_missed, 1):.2%}")
    for cost_label in COST_LEVELS_POINTS:
        total = 0
        clears = 0
        for r in results:
            for bound_data in r.get("bounds", {}).values():
                for h_data in bound_data.get("horizons", {}).values():
                    if "cost_tests" not in h_data:
                        continue
                    total += 1
                    if h_data["cost_tests"][cost_label]["clears"]:
                        clears += 1
        print(f"  {cost_label}: {clears} / {total} day-bound-horizon combinations clear costs")


if __name__ == "__main__":
    main()
