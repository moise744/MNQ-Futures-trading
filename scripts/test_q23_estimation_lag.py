"""Runs the pre-registered Q23/Q43 estimation-lag test
(reports/PHASE4_Q23_ESTIMATION_LAG_PREREGISTRATION.md): does a fast
(100-trade window) regime-estimator reading correlate with a slow
(1000-trade window) reading measured LATER (2s/10s/30s ahead), and how
does that compare to the contemporaneous (0s) correlation? Tests eta
(engine.features.regime.ContinuationRatioEstimator) and Kyle's lambda
(engine.features.regime.KyleLambdaEstimator), both reused unchanged.
2020 data only (discovery/falsification, RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from collections import deque
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol, iter_canonical_events
from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction
from engine.features.regime import ContinuationRatioEstimator, KyleLambdaEstimator
from engine.features.significance import block_bootstrap_correlation

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

FAST_WINDOW = 100
SLOW_WINDOW = 1000
CHECKPOINT_EVERY_N_TRADES = 50
HORIZONS_NS = {"0s (contemporaneous)": 0, "2s": 2_000_000_000, "10s": 10_000_000_000, "30s": 30_000_000_000}
BOOTSTRAP_BLOCK_SIZE = 15
N_BOOTSTRAP = 2000


def lead_lag_pairs(checkpoints: list[tuple], fast_idx: int, slow_idx: int, horizon_ns: int) -> tuple[list[float], list[float]]:
    xs: list[float] = []
    ys: list[float] = []
    n = len(checkpoints)
    if horizon_ns == 0:
        for row in checkpoints:
            xs.append(row[fast_idx])
            ys.append(row[slow_idx])
        return xs, ys
    j = 0
    for i in range(n):
        target_ts = checkpoints[i][0] + horizon_ns
        while j < n and checkpoints[j][0] < target_ts:
            j += 1
        if j >= n:
            break
        xs.append(checkpoints[i][fast_idx])
        ys.append(checkpoints[j][slow_idx])
    return xs, ys


def run(path: Path, max_events: int = 300_000) -> dict:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    outright_volumes = {iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")}
    dominant = max(outright_volumes, key=outright_volumes.get)
    print(f"{path.name}: dominant outright = {raw_symbols[dominant]}", flush=True)

    builder = BookBuilder(strict=False)
    eta_fast = ContinuationRatioEstimator(dominant, window_trades=FAST_WINDOW)
    eta_slow = ContinuationRatioEstimator(dominant, window_trades=SLOW_WINDOW)
    lambda_fast = KyleLambdaEstimator(dominant, window_trades=FAST_WINDOW)
    lambda_slow = KyleLambdaEstimator(dominant, window_trades=SLOW_WINDOW)
    recent_trade_ts: deque = deque(maxlen=FAST_WINDOW)

    checkpoints: list[tuple] = []  # (ts, eta_fast, eta_slow, lambda_fast, lambda_slow)
    trade_count = 0
    last_checkpoint_trade_count = -CHECKPOINT_EVERY_N_TRADES
    fast_window_durations_ns: list[int] = []

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event)
        eta_fast.on_event(event)
        eta_slow.on_event(event)
        lambda_fast.on_event(event)
        lambda_slow.on_event(event)
        for m in event.mutations:
            if m.action == CanonicalAction.TRADE and m.instrument_id == dominant:
                trade_count += 1
                recent_trade_ts.append(m.ts_event)
        n += 1
        if n >= max_events:
            break

        if (
            eta_fast.is_warm and eta_slow.is_warm and lambda_fast.is_warm and lambda_slow.is_warm
            and (trade_count - last_checkpoint_trade_count) >= CHECKPOINT_EVERY_N_TRADES
        ):
            last_checkpoint_trade_count = trade_count
            ef, es = eta_fast.eta, eta_slow.eta
            lf, ls = lambda_fast.compute().lam, lambda_slow.compute().lam
            if None not in (ef, es, lf, ls):
                checkpoints.append((event.ts_event, ef, es, lf, ls))
                if len(recent_trade_ts) == FAST_WINDOW:
                    fast_window_durations_ns.append(recent_trade_ts[-1] - recent_trade_ts[0])

    print(f"  events={n} trades={trade_count} checkpoints={len(checkpoints)}", flush=True)
    if fast_window_durations_ns:
        fast_window_durations_ns.sort()
        median_ms = fast_window_durations_ns[len(fast_window_durations_ns) // 2] / 1e6
        print(f"  median wall-clock duration of the {FAST_WINDOW}-trade fast window: {median_ms:.1f} ms", flush=True)
    else:
        median_ms = None

    result = {"file": path.name, "n_checkpoints": len(checkpoints), "median_fast_window_ms": median_ms, "estimators": {}}

    if len(checkpoints) < 10:
        print("  UNTESTABLE: too few checkpoints for a meaningful lead-lag analysis", flush=True)
        result["untestable"] = True
        return result

    for est_name, fast_idx, slow_idx in (("eta", 1, 2), ("kyle_lambda", 3, 4)):
        print(f"  -- {est_name} --", flush=True)
        result["estimators"][est_name] = {}
        for h_label, h_ns in HORIZONS_NS.items():
            xs, ys = lead_lag_pairs(checkpoints, fast_idx, slow_idx, h_ns)
            if len(xs) < 10:
                print(f"    [{h_label}] insufficient paired observations (n={len(xs)}), skipping", flush=True)
                result["estimators"][est_name][h_label] = {"n": len(xs)}
                continue
            try:
                boot = block_bootstrap_correlation(xs, ys, block_size=BOOTSTRAP_BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP)
            except ValueError as exc:
                print(f"    [{h_label}] correlation undefined (n={len(xs)}): {exc}", flush=True)
                result["estimators"][est_name][h_label] = {"n": len(xs), "error": str(exc)}
                continue
            tag = "SIGNIFICANT" if boot.significant_at_05 else "not significant"
            print(f"    [{h_label}] n={len(xs)} corr={boot.point_estimate:+.4f} "
                  f"95% CI=[{boot.ci_low:+.4f}, {boot.ci_high:+.4f}] p={boot.p_value:.4f} {tag}", flush=True)
            result["estimators"][est_name][h_label] = {
                "n": len(xs), "corr": boot.point_estimate, "p": boot.p_value,
                "significant": boot.significant_at_05, "ci_low": boot.ci_low, "ci_high": boot.ci_high,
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
