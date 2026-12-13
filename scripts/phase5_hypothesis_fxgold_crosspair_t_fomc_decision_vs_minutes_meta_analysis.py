"""FX & XAU/USD track, cross-pair Phase 5 -- Hypothesis T: FOMC
decision-vs-minutes, pooled 3-pair meta-analysis.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_T_PREREGISTRATION.md`. Combines
the already-closed, already-reported p-values from USD/JPY-S, EUR/USD-M,
and GBP/USD-M via Stouffer's weighted Z-score method -- no new price data
is collected or re-analyzed; this is a meta-analysis of already-frozen
results.
"""
from __future__ import annotations

import numpy as np
from scipy import stats

# Already-reported results from the three closed, individually pre-registered
# hypotheses (reports/FXGOLD_{USDJPY_S,EURUSD_M,GBPUSD_M}_PHASE5_..._RESULTS.md).
# n = qualifying decision-day count (the weighting sample size per the
# pre-registration's own §2 convention).
DEV_RESULTS = {
    "USDJPY-S": {"p": 0.0916, "n": 87},
    "EURUSD-M": {"p": 0.1248, "n": 87},
    "GBPUSD-M": {"p": 0.0668, "n": 85},
}
VAL_RESULTS = {
    "USDJPY-S": {"p": 0.1620, "n": 24},
    "EURUSD-M": {"p": 0.3400, "n": 24},
    "GBPUSD-M": {"p": 0.3076, "n": 24},
}


def stouffer_combine(results: dict, label: str):
    zs, ws = [], []
    for pair, r in results.items():
        z_i = stats.norm.ppf(1 - r["p"])
        w_i = np.sqrt(r["n"])
        zs.append(z_i)
        ws.append(w_i)
        print(f"  {pair}: p={r['p']:.4f}, n={r['n']}, z={z_i:+.4f}, weight={w_i:.4f}")

    zs = np.array(zs)
    ws = np.array(ws)
    z_combined = np.sum(ws * zs) / np.sqrt(np.sum(ws ** 2))
    p_combined = 1 - stats.norm.cdf(z_combined)

    print(f"\n  {label}: Z_combined={z_combined:+.4f}, p_combined={p_combined:.4f}")
    return z_combined, p_combined


def main():
    print("=" * 78)
    print("GATE 1 -- Development block, pooled Stouffer meta-analysis")
    print("=" * 78)
    z_dev, p_dev = stouffer_combine(DEV_RESULTS, "Development (pooled)")
    gate1_pass = p_dev < 0.05
    print(f"\nGate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block, pooled Stouffer meta-analysis (reported regardless of Gate 1)")
    print("=" * 78)
    z_val, p_val = stouffer_combine(VAL_RESULTS, "Validation (pooled)")
    gate2_pass = p_val < 0.05
    print(f"\nGate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_CROSSPAIR_T RESULT: FOMC decision-vs-minutes pooled 3-pair meta-analysis")
    print("=" * 78)
    print(f"Dev (pooled):  Z={z_dev:+.4f}, p={p_dev:.4f}")
    print(f"Val (pooled):  Z={z_val:+.4f}, p={p_val:.4f}")
    print(f"=== DECISION: FXGOLD_CROSSPAIR_T {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    # Log against USD/JPY's own ledger, per the pre-registration's own disclosed
    # convention for this specific cross-pair trial (0.24 pt.8's never-pooled-
    # BUDGET rule is unaffected -- this is a single trial logged to one ledger,
    # not a merge of ledgers).
    import sys
    sys.path.insert(0, ".")
    from engine.fxgold_usdjpy_variant_budget import log_trial

    trial = log_trial(
        hypothesis_id="FXGOLD_CROSSPAIR_T_fomc_decision_vs_minutes_meta_analysis",
        description="Stouffer weighted Z-score meta-analysis combining the already-closed dev/validation "
                    "p-values from USDJPY-S, EURUSD-M, GBPUSD-M (FOMC decision-vs-minutes magnitude) -- no "
                    "new price data, a genuinely distinct cross-pair statistical design (0.19)",
        parameters={
            "alpha": 0.05, "method": "stouffer_weighted_zscore",
            "dev_z": float(z_dev), "dev_p": float(p_dev),
            "val_z": float(z_val), "val_p": float(p_val),
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="meta-analysis of USDJPY-S/EURUSD-M/GBPUSD-M's own already-closed dev/validation results",
        phase="5",
        n_bets=87 + 87 + 85,
        sharpe_ratio=None,
        return_series=[],
        return_series_horizon="2d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
