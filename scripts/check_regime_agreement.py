"""Phase 4 research question #12: "Can regimes be reliably identified, and
do independent estimators agree?" Also the hypothesis register's own
Section 2 instruction: the four regime estimators "should agree if the
framework is right -- that agreement is itself a built-in consistency
test."

Runs R(h), the eta continuation-ratio, and the variance ratio together
over the same bounded event sample (matching the sample size used in
`scripts/validate_book_reconstruction.py`, so results sit alongside that
report on comparable footing) for three days spanning different regimes,
and reports whether the three independent readings agree on fade/follow.

Classification rule, pre-registered here (decided before running, per
Phase 1's own methodology -- "predict before you confirm"):
- eta: fade if < 0.5, follow if > 0.5, neutral in [0.49, 0.51].
- VR(k) (k=5): fade if < 1, follow if > 1, neutral in [0.95, 1.05].
- R(h): compare the shortest vs. longest resolved horizon's mean value.
  Fade = |R(long)| < |R(short)| * 0.5 (decayed substantially toward
  zero). Follow = |R(long)| >= |R(short)| * 0.8 (largely persists).
  Anything between is neutral/ambiguous.
These thresholds are a reasonable first cut, not a validated finding --
Q23/Q43 (estimation lag, signature-plot noise floor) have not been
addressed, so absolute regime-flip timing is not yet trustworthy. This
script asks a narrower, still-useful question: over one large sample, do
the three estimators' *aggregate* reads point the same direction.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol, iter_canonical_events
from engine.book_builder import BookBuilder
from engine.features.regime import (
    ContinuationRatioEstimator,
    KyleLambdaEstimator,
    PriceResponseEstimator,
    VarianceRatioEstimator,
)

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"


def classify_eta(eta: float | None) -> str:
    if eta is None:
        return "unresolved"
    if eta < 0.49:
        return "fade"
    if eta > 0.51:
        return "follow"
    return "neutral"


def classify_vr(vr: float | None) -> str:
    if vr is None:
        return "unresolved"
    if vr < 0.95:
        return "fade"
    if vr > 1.05:
        return "follow"
    return "neutral"


def classify_r_h(curve: dict[str, float | None]) -> str:
    resolved = [(label, v) for label, v in curve.items() if v is not None]
    if len(resolved) < 2:
        return "unresolved"
    # horizons dict preserves insertion order (100ms..30s) -- first/last
    short_label, short_v = resolved[0]
    long_label, long_v = resolved[-1]
    if abs(short_v) < 1e-9:
        return "unresolved"
    ratio = abs(long_v) / abs(short_v)
    if ratio < 0.5:
        return "fade"
    if ratio >= 0.8:
        return "follow"
    return "neutral"


def run(path: Path, max_events: int = 500_000) -> None:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    outright_volumes = {iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")}
    dominant = max(outright_volumes, key=outright_volumes.get)
    print(f"{path.name}: dominant outright = {raw_symbols[dominant]} (instrument_id={dominant})")

    builder = BookBuilder(strict=False)
    r_h = PriceResponseEstimator(dominant)
    eta_est = ContinuationRatioEstimator(dominant, window_trades=500)
    vr_est = VarianceRatioEstimator(dominant, window_returns=500, k=5)
    lambda_est = KyleLambdaEstimator(dominant, window_trades=500)

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event)
        r_h.on_event(builder, event)
        eta_est.on_event(event)
        vr_est.on_event(event)
        lambda_est.on_event(event)
        n += 1
        if n >= max_events:
            break
    r_h.flush()

    curve = r_h.curve()
    eta = eta_est.eta
    vr_result = vr_est.compute()
    lambda_result = lambda_est.compute()

    r_h_class = classify_r_h(curve)
    eta_class = classify_eta(eta)
    vr_class = classify_vr(vr_result.vr)

    print(f"  events={n} R(h) observations={r_h.n_observations}")
    print(f"  R(h) curve: {curve} -> {r_h_class}")
    print(f"  eta: {eta} (n_pairs in window={len(eta_est._continuations)}) -> {eta_class}")
    print(f"  VR(k=5): {vr_result.vr} (n_returns={vr_result.n_returns}) -> {vr_class}")
    print(f"  Kyle's lambda: {lambda_result.lam} (n={lambda_result.n_observations}) -- no fade/follow "
          f"threshold (see engine/features/regime.py), reported for cross-day comparison only")

    labels = {r_h_class, eta_class, vr_class} - {"unresolved", "neutral"}
    if len(labels) == 0:
        verdict = "ALL NEUTRAL/UNRESOLVED -- no directional regime signal from any estimator"
    elif len(labels) == 1:
        verdict = f"AGREE: all directional estimators say {labels.pop()}"
    else:
        verdict = f"DISAGREE: directional estimators split across {labels} -- a real finding, per Section 2"
    print(f"  VERDICT: {verdict}\n")


def main():
    targets = [
        DATA_DIR / "glbx-mdp3-mnq-mbo-2020-01-02.dbn.zst",
        DATA_DIR / "glbx-mdp3-mnq-mbo-2020-03-13.dbn.zst",
        DATA_DIR / "glbx-mdp3-mnq-mbo-2026-01-02.dbn.zst",
        DATA_DIR / "glbx-mdp3-mnq-mbo-2020-06-15.dbn.zst",
        DATA_DIR / "glbx-mdp3-mnq-mbo-2020-03-20.dbn.zst",
    ]
    for path in targets:
        if not path.exists():
            print(f"SKIP (missing): {path}")
            continue
        run(path)


if __name__ == "__main__":
    main()
