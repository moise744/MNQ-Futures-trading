"""EUR/USD ledger, Hypothesis OO: Germany-vs-USA relative economic
strength (ifo trend minus CFNAI trend) vs. forward EUR/USD return.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_EURUSD_HYPOTHESIS_OO_PREREGISTRATION.md`. Reuses the
already-published, already-verified Discovery-phase construction from
`scripts/eurusd_germany_vs_usa_relative_strength_evidence_gathering.py`
(RESEARCH_RULES.md Part II section II.8, code reuse) unchanged, restricted here
to the single, pre-registered 1-day horizon as the decision-bearing test
statistic -- the 5/10/20-day horizons are reported as non-decision-bearing
context only, matching the pre-registration's own explicit scope.
"""
from __future__ import annotations

import numpy as np

from engine.features.significance import block_bootstrap_correlation
from engine.fxgold_eurusd_variant_budget import log_trial
from scripts.eurusd_germany_vs_usa_relative_strength_evidence_gathering import (
    BLOCK_SIZE,
    DEV_END,
    DEV_START,
    VAL_END,
    VAL_START,
    build_daily,
    build_relative_signal,
    forward_return_after_publish,
)

ALPHA = 0.05
PRIMARY_HORIZON_DAYS = 1
SECONDARY_HORIZONS_DAYS = [5, 10, 20]


def run_gate(sig_block, daily, label: str, horizon_days: int):
    xs = sig_block["relative_strength"].to_numpy()
    fwd = forward_return_after_publish(daily, sig_block["publish_date"], horizon_days)
    paired = [(x, y) for x, y in zip(xs, fwd) if not np.isnan(y)]
    xp = [p[0] for p in paired]
    yp = [p[1] for p in paired]
    res = block_bootstrap_correlation(xp, yp, block_size=BLOCK_SIZE, n_bootstrap=5000, seed=0)
    print(f"  {label} horizon={horizon_days}d: n={len(paired)}, r={res.point_estimate:+.4f}, "
          f"p={res.p_value:.4f}, CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")
    return res, len(paired), yp


def main():
    sig = build_relative_signal()
    dev = sig[(sig["month"] >= DEV_START) & (sig["month"] <= DEV_END)]
    val = sig[(sig["month"] >= VAL_START) & (sig["month"] <= VAL_END)]
    dev_daily = build_daily(DEV_START, "2019-06-30")
    val_daily = build_daily(VAL_START, "2026-08-31")

    print("=" * 78)
    print("GATE 1 -- Development block (2008-2018), PRIMARY horizon = 1 trading day")
    print("=" * 78)
    dev_res, dev_n, dev_returns = run_gate(dev, dev_daily, "Dev", PRIMARY_HORIZON_DAYS)
    gate1_significant = dev_res.p_value < ALPHA
    gate1_correctly_signed = dev_res.point_estimate > 0  # predicted POSITIVE
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(positive)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2019-2025), PRIMARY horizon = 1 trading day")
    print("(reported regardless of Gate 1 for transparency)")
    print("=" * 78)
    val_res, val_n, val_returns = run_gate(val, val_daily, "Val", PRIMARY_HORIZON_DAYS)
    gate2_significant = val_res.p_value < ALPHA
    gate2_correctly_signed = val_res.point_estimate > 0
    gate2_pass = gate2_significant and gate2_correctly_signed
    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(positive)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("SECONDARY, NON-DECISION-BEARING HORIZONS (reported for context only, per the pre-registration)")
    print("=" * 78)
    for h in SECONDARY_HORIZONS_DAYS:
        run_gate(dev, dev_daily, "Dev", h)
        run_gate(val, val_daily, "Val", h)

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_EURUSD_OO RESULT: Germany-vs-USA relative strength vs forward EUR/USD (1d)")
    print("=" * 78)
    print(f"Dev:  r={dev_res.point_estimate:+.4f}, p={dev_res.p_value:.4f}, n={dev_n}")
    print(f"Val:  r={val_res.point_estimate:+.4f}, p={val_res.p_value:.4f}, n={val_n}")
    print(f"=== DECISION: FXGOLD_EURUSD_OO {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="FXGOLD_EURUSD_OO_germany_vs_usa_relative_strength",
        description="Germany ifo (vintage-diagonal, point-in-time-correct) vs USA CFNAI relative economic "
                    "strength differential (expanding-window z-scored), predicting forward EUR/USD 1-day "
                    "return -- the FX Macro Nowcasting Program's first formal test of its own central "
                    "relative-strength thesis, following a Discovery-phase pilot that strengthened under a "
                    "lookahead-safety fix. Owner-authorized to raise EUR/USD's exhausted 40/40 budget.",
        parameters={
            "alpha": ALPHA, "predicted_sign": "positive", "primary_horizon_days": PRIMARY_HORIZON_DAYS,
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="2008-2018 development block",
        phase="5",
        n_bets=dev_n,
        sharpe_ratio=None,
        return_series=dev_returns,
        return_series_horizon="1d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
