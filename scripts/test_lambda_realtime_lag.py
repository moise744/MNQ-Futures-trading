"""Runs the pre-registered lambda real-time-lag test
(reports/PHASE4_LAMBDA_REALTIME_LAG_PREREGISTRATION.md): is a FAST
(100-trade window, the same fast window already established in
reports/PHASE4_Q23_ESTIMATION_LAG_RESULTS.md), ROLLING Kyle's lambda
reading (a) quick enough in wall-clock terms on actual stress days, and
(b) still able to separate stress from calm the way the slower,
retrospective 500-trade snapshot did
(reports/PHASE6_H13_STRESS_INTENSITY_RESULTS.md)?

Reuses engine.features.regime.KyleLambdaEstimator unchanged, and the
exact checkpoint/wall-clock-duration methodology from
scripts/test_q23_estimation_lag.py (window_trades=100, checkpoint
every 50 trades). 2020 data only (discovery/falsification, RESEARCH_RULES.md
0.20).
"""
from __future__ import annotations

import sys
from collections import deque
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol, iter_canonical_events
from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction
from engine.features.regime import KyleLambdaEstimator

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

FAST_WINDOW = 100  # unchanged from Q23 -- not a new tuning choice
CHECKPOINT_EVERY_N_TRADES = 50  # unchanged from Q23
CALM_CEILING = 0.067  # unchanged from the stress-intensity test's calm cluster max

DAYS = {
    "2020-03-09": "glbx-mdp3-mnq-mbo-2020-03-09.dbn.zst",
    "2020-03-12": "glbx-mdp3-mnq-mbo-2020-03-12.dbn.zst",
    "2020-03-16": "glbx-mdp3-mnq-mbo-2020-03-16.dbn.zst",
    "2020-03-18": "glbx-mdp3-mnq-mbo-2020-03-18.dbn.zst",
    "2020-01-02 (calm ref)": "glbx-mdp3-mnq-mbo-2020-01-02.dbn.zst",
    "2020-02-19 (calm ref)": "glbx-mdp3-mnq-mbo-2020-02-19.dbn.zst",
}


def run(path: Path, max_events: int = 300_000) -> dict:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    outright_volumes = {iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")}
    dominant = max(outright_volumes, key=outright_volumes.get)
    print(f"{path.name}: dominant outright = {raw_symbols[dominant]}", flush=True)

    builder = BookBuilder(strict=False)
    lambda_fast = KyleLambdaEstimator(dominant, window_trades=FAST_WINDOW)
    recent_trade_ts: deque = deque(maxlen=FAST_WINDOW)

    checkpoints_abs_lambda: list[float] = []
    fast_window_durations_ns: list[int] = []
    trade_count = 0
    last_checkpoint_trade_count = -CHECKPOINT_EVERY_N_TRADES

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event)
        lambda_fast.on_event(event)
        for m in event.mutations:
            if m.action == CanonicalAction.TRADE and m.instrument_id == dominant:
                trade_count += 1
                recent_trade_ts.append(m.ts_event)
        n += 1
        if n >= max_events:
            break

        if lambda_fast.is_warm and (trade_count - last_checkpoint_trade_count) >= CHECKPOINT_EVERY_N_TRADES:
            last_checkpoint_trade_count = trade_count
            lam = lambda_fast.compute().lam
            if lam is not None:
                checkpoints_abs_lambda.append(abs(lam))
                if len(recent_trade_ts) == FAST_WINDOW:
                    fast_window_durations_ns.append(recent_trade_ts[-1] - recent_trade_ts[0])

    print(f"  events={n} trades={trade_count} checkpoints={len(checkpoints_abs_lambda)}", flush=True)

    result = {"file": path.name, "n_checkpoints": len(checkpoints_abs_lambda)}

    if fast_window_durations_ns:
        durations_sorted = sorted(fast_window_durations_ns)
        median_ms = durations_sorted[len(durations_sorted) // 2] / 1e6
        p90_ms = durations_sorted[int(len(durations_sorted) * 0.9)] / 1e6
        print(f"  median wall-clock duration of the {FAST_WINDOW}-trade fast window: {median_ms:.1f} ms "
              f"(p90: {p90_ms:.1f} ms)", flush=True)
        result["median_fast_window_ms"] = median_ms
        result["p90_fast_window_ms"] = p90_ms
    else:
        result["median_fast_window_ms"] = None
        result["p90_fast_window_ms"] = None

    if checkpoints_abs_lambda:
        n_above = sum(1 for v in checkpoints_abs_lambda if v > CALM_CEILING)
        frac_above = n_above / len(checkpoints_abs_lambda)
        mean_abs_lambda = sum(checkpoints_abs_lambda) / len(checkpoints_abs_lambda)
        print(f"  mean |lambda_fast| across checkpoints: {mean_abs_lambda:.4f} | "
              f"{n_above}/{len(checkpoints_abs_lambda)} ({frac_above:.1%}) checkpoints above calm ceiling "
              f"({CALM_CEILING})", flush=True)
        result["mean_abs_lambda"] = mean_abs_lambda
        result["frac_above_calm_ceiling"] = frac_above
    else:
        result["mean_abs_lambda"] = None
        result["frac_above_calm_ceiling"] = None

    print(flush=True)
    return result


def main():
    results = []
    for label, name in DAYS.items():
        path = DATA_DIR / name
        if not path.exists():
            print(f"SKIP (missing): {path}")
            continue
        print("=" * 70)
        print(f"DAY: {label} ({name})")
        print("=" * 70)
        r = run(path)
        r["label"] = label
        results.append(r)

    print("=" * 70)
    print("SUMMARY across all days")
    print("=" * 70)
    for r in results:
        print(r)

    print("\n" + "=" * 70)
    print("HEADLINE: wall-clock speed and stress-discrimination, circuit-breaker vs. calm")
    print("=" * 70)
    for r in results:
        speed = f"{r['median_fast_window_ms']:.0f}ms" if r["median_fast_window_ms"] is not None else "N/A"
        disc = f"{r['frac_above_calm_ceiling']:.1%}" if r["frac_above_calm_ceiling"] is not None else "N/A"
        print(f"  {r['label']}: median_fast_window={speed} frac_checkpoints_above_calm_ceiling={disc}")


if __name__ == "__main__":
    main()
