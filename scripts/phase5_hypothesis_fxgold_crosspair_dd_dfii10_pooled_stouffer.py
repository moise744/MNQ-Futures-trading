"""FX & XAU/USD track, cross-pair Phase 5 -- Hypothesis DD: DFII10 real
yield, pooled 3-pair Stouffer meta-analysis.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_DD_PREREGISTRATION.md`. Combines
the already-closed, already-reported p-values from USD/JPY-CC, EUR/USD-AA,
and GBP/USD-AA via Stouffer's weighted Z-score method, using the IDENTICAL
convention already established by Hypothesis T (each pair's own already-
reported two-sided p-value fed directly into the Stouffer z-transform,
without halving) -- no new price data is collected or re-analyzed; this is
a meta-analysis of already-frozen results.
"""
from __future__ import annotations

import numpy as np
from scipy import stats

# Already-reported results from the three closed, individually pre-registered
# hypotheses (reports/FXGOLD_{USDJPY_CC,EURUSD_AA,GBPUSD_AA}_PHASE5_..._RESULTS.md).
# n = matched-day count at the primary (1d) horizon. All three were correctly
# signed in their own predicted direction (verified before combining).
DEV_RESULTS = {
    "USDJPY-CC": {"p": 0.3276, "n": 3338},
    "EURUSD-AA": {"p": 0.1076, "n": 3344},
    "GBPUSD-AA": {"p": 0.5024, "n": 3325},
}
VAL_RESULTS = {
    "USDJPY-CC": {"p": 0.1472, "n": 715},
    "EURUSD-AA": {"p": 0.1136, "n": 715},
    "GBPUSD-AA": {"p": 0.1244, "n": 709},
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
    print("HYPOTHESIS FXGOLD_CROSSPAIR_DD RESULT: DFII10 real yield pooled 3-pair meta-analysis")
    print("=" * 78)
    print(f"Dev (pooled):  Z={z_dev:+.4f}, p={p_dev:.4f}")
    print(f"Val (pooled):  Z={z_val:+.4f}, p={p_val:.4f}")
    print(f"=== DECISION: FXGOLD_CROSSPAIR_DD {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    import sys
    sys.path.insert(0, ".")
    from engine.fxgold_usdjpy_variant_budget import log_trial

    trial = log_trial(
        hypothesis_id="FXGOLD_CROSSPAIR_DD_dfii10_pooled_stouffer",
        description="Stouffer weighted Z-score meta-analysis combining the already-closed dev/validation "
                    "p-values from USDJPY-CC, EURUSD-AA, GBPUSD-AA (DFII10 10yr real yield vs forward 1d "
                    "return) -- no new price data, a genuinely distinct cross-pair statistical design (0.19), "
                    "directly resolving the follow-up GBPUSD-AA's own results explicitly named",
        parameters={
            "alpha": 0.05, "method": "stouffer_weighted_zscore",
            "dev_z": float(z_dev), "dev_p": float(p_dev),
            "val_z": float(z_val), "val_p": float(p_val),
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="meta-analysis of USDJPY-CC/EURUSD-AA/GBPUSD-AA's own already-closed dev/validation results",
        phase="5",
        n_bets=3338 + 3344 + 3325,
        sharpe_ratio=None,
        return_series=[],
        return_series_horizon="1d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
