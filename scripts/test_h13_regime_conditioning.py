"""Runs the pre-registered idea #13 test
(reports/PHASE6_H13_KYLE_LAMBDA_CONDITIONING_PREREGISTRATION.md): on
four NEW, out-of-sample 2020 days (selected by a fixed calendar rule,
not previously used in any test this cycle), does Kyle's lambda
magnitude rank-concord with which mechanism (idea #18 continuation vs
idea #14/H22 reversion) dominates that day -- replicating, out of
sample, the candidate pattern flagged in
reports/PHASE6_REGIME_CONDITIONING_EXPLORATION.md?

Reuses run_h18/run_h22 (now returning structured results) and
KyleLambdaEstimator unchanged. 2020 data only (discovery/falsification,
RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from test_h18_flow_persistence import run as run_h18  # noqa: E402
from test_h22_queue_promotion import run as run_h22  # noqa: E402

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol, iter_canonical_events  # noqa: E402
from engine.book_builder import BookBuilder  # noqa: E402
from engine.features.regime import KyleLambdaEstimator  # noqa: E402

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"
HORIZON = "5s"  # fixed in the pre-registration, not chosen from new data

NEW_DAYS = [
    DATA_DIR / "glbx-mdp3-mnq-mbo-2020-02-19.dbn.zst",
    DATA_DIR / "glbx-mdp3-mnq-mbo-2020-05-20.dbn.zst",
    DATA_DIR / "glbx-mdp3-mnq-mbo-2020-08-19.dbn.zst",
    DATA_DIR / "glbx-mdp3-mnq-mbo-2020-11-18.dbn.zst",
]

# The 5 original exploratory points, from reports/PHASE6_REGIME_CONDITIONING_EXPLORATION.md,
# reported alongside for completeness only (secondary, not scored -- see pre-registration Sec. 3).
ORIGINAL_LAMBDA = {
    "2020-01-02": -0.040,
    "2020-03-13": -0.203,
    "2020-06-15": -0.087,
    "2020-03-20": -0.285,
    "2026-01-02": -0.053,
}


def compute_lambda(path: Path, max_events: int = 500_000) -> float | None:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    outright_volumes = {iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")}
    dominant = max(outright_volumes, key=outright_volumes.get)

    builder = BookBuilder(strict=False)
    lambda_est = KyleLambdaEstimator(dominant, window_trades=500)

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event)
        lambda_est.on_event(event)
        n += 1
        if n >= max_events:
            break
    result = lambda_est.compute()
    print(f"  Kyle's lambda (n={result.n_observations}): {result.lam}", flush=True)
    return result.lam


def net_continuation_lean(h18_result: dict, h22_result: dict, horizon: str) -> int:
    continuation_component = 0
    h18h = h18_result.get("horizons", {}).get(horizon)
    if h18h is not None and h18h["significant"]:
        continuation_component = 1 if h18h["diff"] > 0 else -1

    reversion_component = 0
    h22h = h22_result.get("horizons", {}).get(horizon)
    if h22h is not None and h22h["significant"] and h22h["prediction_holds"]:
        reversion_component = 1

    return continuation_component - reversion_component


def main():
    rows = []
    for path in NEW_DAYS:
        if not path.exists():
            print(f"SKIP (missing): {path}")
            continue
        print("=" * 70)
        print(f"DAY: {path.name}")
        print("=" * 70)
        print("-- Kyle's lambda --", flush=True)
        lam = compute_lambda(path)
        print("-- idea #18 (flow persistence) --", flush=True)
        h18_result = run_h18(path)
        print("-- idea #14/H22 (queue promotion) --", flush=True)
        h22_result = run_h22(path)
        lean = net_continuation_lean(h18_result, h22_result, HORIZON)
        print(f"  SUMMARY: lambda={lam} net_continuation_lean({HORIZON})={lean}\n", flush=True)
        rows.append({"file": path.name, "lambda": lam, "abs_lambda": abs(lam) if lam is not None else None, "lean": lean})

    print("=" * 70)
    print("PAIRWISE RANK-CONCORDANCE CHECK (new out-of-sample days only)")
    print("=" * 70)
    concordant, discordant, tied = 0, 0, 0
    for a, b in combinations(rows, 2):
        if a["abs_lambda"] is None or b["abs_lambda"] is None:
            continue
        lambda_says_a_more_reversion = a["abs_lambda"] > b["abs_lambda"]
        lean_says_a_more_reversion = a["lean"] < b["lean"]
        lambda_tie = a["abs_lambda"] == b["abs_lambda"]
        lean_tie = a["lean"] == b["lean"]
        if lambda_tie or lean_tie:
            outcome = "TIE (excluded)"
            tied += 1
        elif lambda_says_a_more_reversion == lean_says_a_more_reversion:
            outcome = "CONCORDANT"
            concordant += 1
        else:
            outcome = "DISCORDANT"
            discordant += 1
        print(f"  {a['file']} (|lam|={a['abs_lambda']:.3f}, lean={a['lean']}) vs "
              f"{b['file']} (|lam|={b['abs_lambda']:.3f}, lean={b['lean']}) -> {outcome}")

    print(f"\nTotal: concordant={concordant} discordant={discordant} tied={tied} "
          f"(bar for 'confirms': concordant >= 4 of 6; 'falsifies': discordant >= 4 of 6)")
    if concordant >= 4:
        print("VERDICT: CONFIRMS the out-of-sample directional replication (per pre-registered bar).")
    elif discordant >= 4:
        print("VERDICT: FALSIFIES -- majority discordant, opposite of the exploratory pattern.")
    else:
        print("VERDICT: NULL/INCONCLUSIVE -- no clear majority either way.")

    print("\n" + "=" * 70)
    print("SECONDARY (not scored): combined with the 5 original exploratory points")
    print("=" * 70)
    for r in rows:
        print(f"  {r['file']}: lambda={r['lambda']}")
    for f, lam in ORIGINAL_LAMBDA.items():
        print(f"  {f} (original, in-sample-generating): lambda={lam}")


if __name__ == "__main__":
    main()
