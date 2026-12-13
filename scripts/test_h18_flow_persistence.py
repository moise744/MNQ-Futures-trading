"""Runs the pre-registered idea #18 test
(reports/PHASE5_H18_FLOW_PERSISTENCE_PREREGISTRATION.md): compares the
burst-conditioned price-response curve (engine.features.flow_persistence.
BurstConditionedResponse) against the already-published unconditional R(h)
baseline, on 2020 data only (discovery/falsification, RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol, iter_canonical_events
from engine.book_builder import BookBuilder
from engine.features.flow_persistence import BurstConditionedResponse
from engine.features.markout import count_by_horizon
from engine.features.regime import PriceResponseEstimator
from engine.features.significance import block_bootstrap_difference, ordered_values_for_horizon

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

# 10-second trailing flow window: long enough to smooth over single-trade
# noise, short enough to plausibly capture "one ongoing metaorder" rather
# than an entire session's drift. Not tuned -- a first reasonable choice,
# stated so it can be revisited.
FLOW_WINDOW_NS = 10_000_000_000
PARTICIPATION_THRESHOLD = 0.5
MIN_WINDOW_VOLUME = 20

# Block bootstrap block size (engine.features.significance): observations
# from the same burst or nearby moments in time are correlated with each
# other. 15 is a first reasonable choice (order-of-magnitude guess at how
# many observations a single episode's correlation might span), not tuned
# -- stated explicitly so it can be revisited rather than trusted blindly.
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
    conditional = BurstConditionedResponse(
        dominant,
        flow_window_ns=FLOW_WINDOW_NS,
        participation_threshold=PARTICIPATION_THRESHOLD,
        min_window_volume=MIN_WINDOW_VOLUME,
    )

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event)
        unconditional.on_event(builder, event)
        conditional.on_event(builder, event)
        n += 1
        if n >= max_events:
            break
    unconditional.flush()
    conditional.flush()

    u = unconditional.curve()
    c = conditional.curve()
    u_n = count_by_horizon(unconditional._tracker.completed, unconditional._tracker.horizons_ns)
    c_n = count_by_horizon(conditional._tracker.completed, conditional._tracker.horizons_ns)

    print(f"  events={n}", flush=True)
    print(f"  UNCONDITIONAL R(h) (total fills tracked={unconditional.n_observations}): {u}", flush=True)
    print(f"  UNCONDITIONAL resolved-N per horizon: {u_n}", flush=True)
    print(
        f"  BURST-CONDITIONED R(h) (total fills tracked={conditional.n_observations}, "
        f"{conditional.n_bursts_flagged} burst-qualifying trades seen): {c}",
        flush=True,
    )
    print(f"  BURST-CONDITIONED resolved-N per horizon: {c_n}", flush=True)

    print("  per-horizon comparison (conditional vs unconditional), with block-bootstrap significance:", flush=True)
    per_horizon: dict = {}
    for label in u:
        uv, cv = u.get(label), c.get(label)
        if uv is None or cv is None:
            print(f"    {label}: insufficient data", flush=True)
            continue
        more_persistent = abs(cv) > abs(uv)
        u_vals = ordered_values_for_horizon(unconditional._tracker.completed, label)
        c_vals = ordered_values_for_horizon(conditional._tracker.completed, label)
        boot = block_bootstrap_difference(
            c_vals, u_vals,
            block_size_a=BOOTSTRAP_BLOCK_SIZE, block_size_b=BOOTSTRAP_BLOCK_SIZE,
            n_bootstrap=N_BOOTSTRAP,
        )
        print(f"    {label}: unconditional={uv:+.4f} (n={u_n[label]}) conditional={cv:+.4f} (n={c_n[label]}) "
              f"-> conditional {'MORE' if more_persistent else 'NOT more'} persistent | "
              f"diff={boot.point_estimate:+.4f} 95% CI=[{boot.ci_low:+.4f}, {boot.ci_high:+.4f}] "
              f"p={boot.p_value:.4f} {'SIGNIFICANT' if boot.significant_at_05 else 'not significant'}",
              flush=True)
        per_horizon[label] = {
            "conditional_mean": cv, "unconditional_mean": uv,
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
