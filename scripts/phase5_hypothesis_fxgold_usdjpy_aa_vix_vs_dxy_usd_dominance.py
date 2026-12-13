"""FX & XAU/USD track, USD/JPY-ledger Phase 5 -- Hypothesis AA: VIX vs.
broad dollar index (direct test of "USD as dominant safe haven").

Executed EXACTLY as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_AA_PREREGISTRATION.md`. Directly
motivated by, and follows on from, Hypotheses C and Z's own results
(both indirectly suggesting USD dominance on USD/JPY specifically) -- this
tests the claim directly on the broad trade-weighted dollar index (DTWEXBGS)
rather than inferring it from a single pair's own behavior.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fxgold_usdjpy_variant_budget import log_trial

ALPHA = 0.05
VIX_PATH = "data/external_macro/fred_vixcls.csv"
DXY_PATH = "data/external_macro/fred_dtwexbgs.csv"

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_panel(start: str, end: str) -> pd.DataFrame:
    vix = pd.read_csv(VIX_PATH)
    vix["date_only"] = pd.to_datetime(vix["observation_date"]).dt.date
    vix = vix.sort_values("date_only")
    vix["VIXCLS"] = pd.to_numeric(vix["VIXCLS"], errors="coerce")
    vix["vix_change"] = vix["VIXCLS"].diff()

    dxy = pd.read_csv(DXY_PATH)
    dxy["date_only"] = pd.to_datetime(dxy["observation_date"]).dt.date
    dxy = dxy.sort_values("date_only").reset_index(drop=True)
    dxy["DTWEXBGS"] = pd.to_numeric(dxy["DTWEXBGS"], errors="coerce")
    log_dxy = np.log(dxy["DTWEXBGS"].to_numpy())
    dxy["dxy_fwd_ret"] = np.r_[log_dxy[1:] - log_dxy[:-1], [np.nan]]

    panel = vix[["date_only", "vix_change"]].merge(
        dxy[["date_only", "dxy_fwd_ret"]], on="date_only", how="inner"
    )
    panel = panel[(panel["date_only"] >= pd.to_datetime(start).date()) &
                   (panel["date_only"] <= pd.to_datetime(end).date())]
    panel = panel.sort_values("date_only").reset_index(drop=True)
    panel = panel.dropna(subset=["vix_change", "dxy_fwd_ret"])
    return panel


def run_gate(panel: pd.DataFrame, label: str):
    res = block_bootstrap_correlation(
        panel["vix_change"].tolist(), panel["dxy_fwd_ret"].tolist(),
        block_size=1, n_bootstrap=5000, seed=0,
    )
    print(f"\n--- {label} ---")
    print(f"  n={len(panel)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")
    return res


def main():
    print("Loading VIX (FRED VIXCLS) and broad dollar index (FRED DTWEXBGS)...")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_panel = build_panel(DEV_START, DEV_END)
    dev_res = run_gate(dev_panel, "Development 2008-2021")

    gate1_significant = dev_res.p_value < ALPHA
    gate1_correctly_signed = dev_res.point_estimate > 0  # predicted POSITIVE
    gate1_pass = gate1_significant and gate1_correctly_signed

    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(positive)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2022-2024), reported regardless of Gate 1 for transparency")
    print("=" * 78)
    val_panel = build_panel(VAL_START, VAL_END)
    val_res = run_gate(val_panel, "Validation 2022-2024")

    gate2_significant = val_res.p_value < ALPHA
    gate2_correctly_signed = val_res.point_estimate > 0
    gate2_pass = gate2_significant and gate2_correctly_signed

    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(positive)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_USDJPY_AA RESULT: VIX change vs forward broad-dollar-index (DTWEXBGS) return")
    print("=" * 78)
    print(f"Dev:  r={dev_res.point_estimate:+.4f}, p={dev_res.p_value:.4f}, n={len(dev_panel)}")
    print(f"Val:  r={val_res.point_estimate:+.4f}, p={val_res.p_value:.4f}, n={len(val_panel)}")
    print(f"=== DECISION: FXGOLD_USDJPY_AA {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="FXGOLD_USDJPY_AA_vix_vs_dxy_usd_dominance",
        description="Daily VIX change vs forward 1-day broad trade-weighted dollar index (DTWEXBGS) return -- "
                    "a direct, first-order test of the 'USD as dominant safe haven' reading motivated by "
                    "Hypotheses C and Z's own wrong-signed-relative-to-classic-JPY-safe-haven results, tested "
                    "on the broad dollar index directly rather than inferred from a single pair",
        parameters={
            "alpha": ALPHA, "predicted_sign": "positive",
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="2008-2021 development block",
        phase="5",
        n_bets=len(dev_panel),
        sharpe_ratio=None,
        return_series=dev_panel["dxy_fwd_ret"].tolist(),
        return_series_horizon="1d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
