"""FX & XAU/USD track, GBP/USD Phase 5 -- Hypothesis GG: advanced-foreign-
economies dollar index (DTWEXAFEGS) momentum, a G10-targeted refinement of
the DTWEXBGS momentum family (Hypotheses F/BB/CC).

Executed EXACTLY as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_GG_PREREGISTRATION.md`. Tested on
GBP/USD first this round (disclosed in the pre-registration) -- this pair
has not yet gone first for a new predictor this session.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from engine.fx_corpus import load_range, resample

ALPHA = 0.05
SYMBOL = "gbpusd"
DTWEXAFEGS_PATH = "data/external_macro/fred_dtwexafegs.csv"

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_panel(start: str, end: str) -> pd.DataFrame:
    dxy = pd.read_csv(DTWEXAFEGS_PATH)
    dxy["date_only"] = pd.to_datetime(dxy["observation_date"]).dt.date
    dxy = dxy.sort_values("date_only").reset_index(drop=True)
    dxy["DTWEXAFEGS"] = pd.to_numeric(dxy["DTWEXAFEGS"], errors="coerce")
    dxy = dxy.dropna(subset=["DTWEXAFEGS"]).reset_index(drop=True)
    log_dxy = np.log(dxy["DTWEXAFEGS"].to_numpy())
    dxy["dtwexafegs_mom"] = np.r_[[np.nan], log_dxy[1:] - log_dxy[:-1]]
    dxy = dxy.dropna(subset=["dtwexafegs_mom"])

    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None).dt.date
    daily = daily.sort_values("date_only").reset_index(drop=True).dropna(subset=["close"])
    log_close = np.log(daily["close"].to_numpy())
    daily["fwd_ret"] = np.r_[log_close[1:] - log_close[:-1], [np.nan]]

    panel = dxy[["date_only", "dtwexafegs_mom"]].merge(
        daily[["date_only", "fwd_ret"]], on="date_only", how="inner"
    )
    panel = panel[(panel["date_only"] >= pd.to_datetime(start).date()) &
                   (panel["date_only"] <= pd.to_datetime(end).date())]
    panel = panel.sort_values("date_only").reset_index(drop=True)
    return panel.dropna(subset=["dtwexafegs_mom", "fwd_ret"])


def run_gate(panel: pd.DataFrame, label: str):
    x = panel["dtwexafegs_mom"].to_numpy()
    y = panel["fwd_ret"].to_numpy()
    r, p = stats.pearsonr(x, y)
    print(f"\n--- {label} ---")
    print(f"  n={len(x)}")
    print(f"  Pearson r={r:+.4f}, p={p:.4f}")
    return r, p, len(x)


def main():
    print("Loading GBP/USD daily closes + DTWEXAFEGS (advanced foreign economies dollar index) for momentum test...")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_panel = build_panel(DEV_START, DEV_END)
    r1, p1, n1 = run_gate(dev_panel, "Development 2008-2021")

    gate1_significant = p1 < ALPHA
    gate1_correctly_signed = r1 < 0  # predicted NEGATIVE (USD-per-GBP convention)
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(negative)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2022-2024), reported regardless of Gate 1 for transparency")
    print("=" * 78)
    val_panel = build_panel(VAL_START, VAL_END)
    r2, p2, n2 = run_gate(val_panel, "Validation 2022-2024")

    gate2_significant = p2 < ALPHA
    gate2_correctly_signed = r2 < 0
    gate2_pass = gate2_significant and gate2_correctly_signed
    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(negative)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_GBPUSD_GG RESULT: DTWEXAFEGS momentum vs forward GBP/USD return")
    print("=" * 78)
    print(f"Dev:  r={r1:+.4f}, p={p1:.4f}, n={n1}")
    print(f"Val:  r={r2:+.4f}, p={p2:.4f}, n={n2}")
    print(f"=== DECISION: FXGOLD_GBPUSD_GG {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    from engine.fxgold_gbpusd_variant_budget import log_trial

    trial = log_trial(
        hypothesis_id="FXGOLD_GBPUSD_GG_dtwexafegs_momentum",
        description="DTWEXAFEGS (advanced foreign economies dollar index) own already-realized prior-day "
                    "momentum vs forward 1-day GBP/USD log return -- a G10-targeted refinement of the "
                    "DTWEXBGS momentum family (Hypotheses F/BB/CC), GBP is a literal constituent of this "
                    "sub-index unlike the broad index, raw-edge test only",
        parameters={
            "alpha": ALPHA, "predicted_sign": "negative",
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="2008-2021 development block",
        phase="5",
        n_bets=n1,
        sharpe_ratio=None,
        return_series=dev_panel["fwd_ret"].tolist(),
        return_series_horizon="1d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
