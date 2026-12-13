"""FX & XAU/USD track, cross-pair Phase 5 -- Hypothesis JJ: RSAFS retail
sales, pooled 3-pair Stouffer meta-analysis.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_JJ_PREREGISTRATION.md`. Combines
the already-closed, already-reported results from USD/JPY-II, EUR/USD-EE,
and GBP/USD-FF via Stouffer's weighted Z-score method -- no new price data
is collected or re-analyzed; this is a meta-analysis of already-frozen
results.

METHODOLOGICAL NOTE, frozen in the pre-registration before this script was
run: unlike Hypotheses T and DD (whose own inputs were ALL already
correctly signed, letting them feed two-sided p-values directly into
z = norm.ppf(1-p)), this hypothesis's own inputs are NOT uniformly
correctly signed on the development block (EURUSD-EE and GBPUSD-FF were
both wrong-signed there). This script therefore converts each input to a
properly SIGNED one-tailed p-value in its own predicted direction before
combining -- p_one = p_two/2 if correctly signed, p_one = 1 - p_two/2 if
wrong-signed -- the standard, correct way to combine directional evidence
via Stouffer's method when input signs differ.
"""
from __future__ import annotations

import numpy as np
from scipy import stats

# Already-reported results from the three closed, individually pre-registered
# hypotheses (reports/FXGOLD_{USDJPY_II,EURUSD_EE,GBPUSD_FF}_PHASE5_..._RESULTS.md).
# "correct" = whether the raw correlation matched that hypothesis's own predicted sign.
DEV_RESULTS = {
    "USDJPY-II": {"p_two": 0.6308, "n": 167, "correct": True},
    "EURUSD-EE": {"p_two": 0.2966, "n": 167, "correct": False},
    "GBPUSD-FF": {"p_two": 0.0975, "n": 167, "correct": False},
}
VAL_RESULTS = {
    "USDJPY-II": {"p_two": 0.1299, "n": 35, "correct": True},
    "EURUSD-EE": {"p_two": 0.0121, "n": 35, "correct": True},
    "GBPUSD-FF": {"p_two": 0.0736, "n": 35, "correct": True},
}


def signed_one_tailed_p(p_two: float, correct: bool) -> float:
    return p_two / 2.0 if correct else 1.0 - p_two / 2.0


def stouffer_combine(results: dict, label: str):
    zs, ws = [], []
    for pair, r in results.items():
        p_one = signed_one_tailed_p(r["p_two"], r["correct"])
        z_i = stats.norm.ppf(1 - p_one)
        w_i = np.sqrt(r["n"])
        zs.append(z_i)
        ws.append(w_i)
        print(f"  {pair}: p_two={r['p_two']:.4f}, correct_sign={r['correct']}, "
              f"p_one={p_one:.4f}, n={r['n']}, z={z_i:+.4f}, weight={w_i:.4f}")

    zs = np.array(zs)
    ws = np.array(ws)
    z_combined = np.sum(ws * zs) / np.sqrt(np.sum(ws ** 2))
    p_combined = 1 - stats.norm.cdf(z_combined)

    print(f"\n  {label}: Z_combined={z_combined:+.4f}, p_combined={p_combined:.4f}")
    return z_combined, p_combined


def main():
    print("=" * 78)
    print("GATE 1 -- Development block, pooled Stouffer meta-analysis (signed one-tailed inputs)")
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
    print("HYPOTHESIS FXGOLD_CROSSPAIR_JJ RESULT: RSAFS retail sales pooled 3-pair meta-analysis")
    print("=" * 78)
    print(f"Dev (pooled):  Z={z_dev:+.4f}, p={p_dev:.4f}")
    print(f"Val (pooled):  Z={z_val:+.4f}, p={p_val:.4f}")
    print(f"=== DECISION: FXGOLD_CROSSPAIR_JJ {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    import sys
    sys.path.insert(0, ".")
    from engine.fxgold_usdjpy_variant_budget import log_trial

    trial = log_trial(
        hypothesis_id="FXGOLD_CROSSPAIR_JJ_rsafs_pooled_stouffer",
        description="Stouffer weighted Z-score meta-analysis combining the already-closed dev/validation "
                    "results from USDJPY-II, EURUSD-EE, GBPUSD-FF (RSAFS retail sales growth vs forward "
                    "monthly return) -- no new price data, uses SIGNED one-tailed p-values (not the T/DD "
                    "shortcut) since dev-block inputs are not uniformly correctly signed, a genuinely "
                    "distinct cross-pair statistical design (0.19), directly named in GBPUSD-FF's own results",
        parameters={
            "alpha": 0.05, "method": "stouffer_weighted_zscore_signed",
            "dev_z": float(z_dev), "dev_p": float(p_dev),
            "val_z": float(z_val), "val_p": float(p_val),
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="meta-analysis of USDJPY-II/EURUSD-EE/GBPUSD-FF's own already-closed dev/validation results",
        phase="5",
        n_bets=167 + 167 + 167,
        sharpe_ratio=None,
        return_series=[],
        return_series_horizon="1mo",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
