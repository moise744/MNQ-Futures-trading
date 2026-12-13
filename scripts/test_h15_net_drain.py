"""Runs the pre-registered idea #15 test
(reports/PHASE5_H15_NET_DRAIN_PREREGISTRATION.md): is a level's net
order flow (trailing 1s change in displayed size) more negative
(depleting) immediately before it breaks (a promotion) than at a
typical, systematically-sampled moment? The one leading-indicator
candidate tested this cycle -- every prior test characterized forward
response after an event, not what precedes and might predict one.

Reuses NetDrainTracker (engine/features/net_drain.py), a new,
purpose-built, minimal detector. 2020 data only
(discovery/falsification, RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol, iter_canonical_events
from engine.book_builder import BookBuilder
from engine.features.net_drain import NetDrainTracker
from engine.features.significance import block_bootstrap_difference

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

DRAIN_WINDOW_NS = 1_000_000_000  # 1s, pre-registered
CONTROL_SAMPLE_EVERY_N = 20
BOOTSTRAP_BLOCK_SIZE = 15
N_BOOTSTRAP = 2000


def run(path: Path, max_events: int = 300_000) -> dict:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    outright_volumes = {iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")}
    dominant = max(outright_volumes, key=outright_volumes.get)
    print(f"{path.name}: dominant outright = {raw_symbols[dominant]}", flush=True)

    builder = BookBuilder(strict=False)
    tracker = NetDrainTracker(dominant, drain_window_ns=DRAIN_WINDOW_NS, control_sample_every_n=CONTROL_SAMPLE_EVERY_N)

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event)
        tracker.on_event(builder, event)
        n += 1
        if n >= max_events:
            break

    n_cases, n_controls = tracker.n_cases, tracker.n_controls
    print(f"  events={n} cases(warm pre-promotion)={n_cases} controls(sampled quiet moments)={n_controls}", flush=True)

    result = {"file": path.name, "n_cases": n_cases, "n_controls": n_controls}

    if n_cases < 2 or n_controls < 2:
        print("  UNTESTABLE: insufficient cases and/or controls for a significance test", flush=True)
        result["untestable"] = True
        return result

    case_vals = [c.drain for c in sorted(tracker.cases, key=lambda o: o.ts_event)]
    control_vals = [c.drain for c in sorted(tracker.controls, key=lambda o: o.ts_event)]
    mean_case = sum(case_vals) / len(case_vals)
    mean_control = sum(control_vals) / len(control_vals)
    boot = block_bootstrap_difference(
        case_vals, control_vals,
        block_size_a=BOOTSTRAP_BLOCK_SIZE, block_size_b=BOOTSTRAP_BLOCK_SIZE,
        n_bootstrap=N_BOOTSTRAP,
    )
    tag = "SIGNIFICANT" if boot.significant_at_05 else "not significant"
    print(f"  case_mean_drain={mean_case:+.4f} control_mean_drain={mean_control:+.4f} "
          f"diff(case-control)={boot.point_estimate:+.4f} 95% CI=[{boot.ci_low:+.4f}, {boot.ci_high:+.4f}] "
          f"p={boot.p_value:.4f} {tag}", flush=True)
    result.update({
        "case_mean": mean_case, "control_mean": mean_control,
        "diff": boot.point_estimate, "p": boot.p_value, "significant": boot.significant_at_05,
        "untestable": False,
    })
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
