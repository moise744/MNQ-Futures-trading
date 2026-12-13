"""FX & XAU/USD track, USD/JPY Phase 5 -- Hypothesis VV: extreme-single-
day-move reversal, conditioned on HIGH-VIX regime.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_VV_PREREGISTRATION.md`. Reuses
Hypothesis L's own frozen extreme-move construction (RESEARCH_RULES.md 0.11),
restricted to the high-VIX regime using the dev-block-frozen median VIX
already established in Hypothesis UU and this session's other screens.
Nothing here may be adjusted based on the validation-block result
(RESEARCH_RULES.md 0.20). The dev-block result was already examined via a
Discovery-phase screen before pre-registration (RESEARCH_RULES.md 0.20's explicit
allowance); the validation block has NOT been touched until this run.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fxgold_usdjpy_variant_budget import log_trial
from scripts.phase5_hypothesis_fxgold_usdjpy_l_extreme_move_reversal import (
    FWD_DAYS, PCTILE_THRESHOLD, build_daily_returns, restrict_to_window,
)
from scripts.usdjpy_vix_regime_directional_interaction_evidence_gathering import load_vix, vix_on_or_before

ALPHA = 0.05
DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_high_vix_extreme_panel(daily: pd.DataFrame, vix, median_vix: float) -> pd.DataFrame:
    extreme = daily.copy()
    extreme["vix"] = extreme["date_only"].apply(lambda d: vix_on_or_before(vix, pd.Timestamp(d)))
    extreme = extreme.dropna(subset=["vix", f"fwd_ret_{FWD_DAYS}d"])
    return extreme[extreme["vix"] >= median_vix]


def run_gate(panel: pd.DataFrame, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)} qualifying high-VIX extreme-move days")
    if len(panel) < 5:
        print("  Too few observations to test meaningfully.")
        return None
    res = block_bootstrap_correlation(
        panel["daily_ret"].tolist(), panel[f"fwd_ret_{FWD_DAYS}d"].tolist(),
        block_size=1, n_bootstrap=5000, seed=0,
    )
    print(f"  r={res.point_estimate:+.4f}, p={res.p_value:.4f}, CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")
    gate_pass = (res.point_estimate < 0) and (res.p_value < ALPHA)
    print(f"  Gate (negative AND p<{ALPHA}): {'PASS' if gate_pass else 'FAIL'}")
    return res, gate_pass


def main():
    print("Loading VIX...")
    vix = load_vix()
    dev_vix_values = vix[(vix.index >= pd.Timestamp(DEV_START)) & (vix.index <= pd.Timestamp(DEV_END))]
    median_vix = float(dev_vix_values.median())
    print(f"Dev-block median VIX (frozen threshold): {median_vix:.2f}")

    print(f"\nLoading USD/JPY daily returns, {DEV_START} -> {VAL_END}...")
    full_daily = build_daily_returns(DEV_START, VAL_END)

    dev_daily = restrict_to_window(full_daily, DEV_START, DEV_END)
    threshold = np.percentile(dev_daily["daily_ret"].abs(), PCTILE_THRESHOLD)
    print(f"Extreme-move threshold (frozen from dev block, {PCTILE_THRESHOLD}th percentile): {threshold:.5f}")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021), high-VIX extreme-move days")
    print("=" * 78)
    dev_extreme = dev_daily[dev_daily["daily_ret"].abs() > threshold].dropna(subset=[f"fwd_ret_{FWD_DAYS}d"])
    dev_panel = build_high_vix_extreme_panel(dev_extreme, vix, median_vix)
    dev_result = run_gate(dev_panel, "GATE 1")
    gate1_pass = dev_result is not None and dev_result[1]
    print(f"\nGate 1: {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    val_panel = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, genuinely blind, never before examined)")
        val_daily = restrict_to_window(full_daily, VAL_START, VAL_END)
        val_extreme = val_daily[val_daily["daily_ret"].abs() > threshold].dropna(subset=[f"fwd_ret_{FWD_DAYS}d"])
        val_panel = build_high_vix_extreme_panel(val_extreme, vix, median_vix)
        print("\n" + "=" * 78)
        print("GATE 2 -- Validation block (2022-2024), high-VIX extreme-move days")
        print("=" * 78)
        valid_result = run_gate(val_panel, "GATE 2")
        gate2_pass = valid_result is not None and valid_result[1]
        print(f"\nGate 2: {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*78}\nDECISION: FXGOLD_USDJPY_VV {decision}\n{'='*78}")

    if val_panel is not None:
        logged_series = val_panel[f"fwd_ret_{FWD_DAYS}d"].tolist()
        n_bets = len(dev_panel) + len(val_panel)
    else:
        logged_series = dev_panel[f"fwd_ret_{FWD_DAYS}d"].tolist()
        n_bets = len(dev_panel)

    trial = log_trial(
        hypothesis_id="FXGOLD_USDJPY_VV_extreme_move_vix_regime_reversal",
        description="Extreme single-day USD/JPY move (top 1% |daily_ret|, Hypothesis L's own frozen "
                    "threshold reused), restricted to days where prior VIX close is at/above the dev-block "
                    "median -- a regime-conditioned variant of already-closed Hypothesis L, testing whether a "
                    "validated volatility regime (Hypothesis UU) identifies when this directional reversal "
                    "mechanism becomes more reliable. Owner-directed investigation.",
        parameters={
            "alpha": ALPHA, "predicted_sign": "negative", "pctile_threshold": PCTILE_THRESHOLD,
            "fwd_days": FWD_DAYS, "frozen_extreme_threshold": float(threshold), "median_vix": median_vix,
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="dev_2008_2021_high_vix_then_validation_2022_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="5d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
