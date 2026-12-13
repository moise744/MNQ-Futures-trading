"""FX & XAU/USD track, USD/JPY -- budget-free Phase 10 diagnostic
(RESEARCH_RULES.md 0.20, no variant-budget cost): does Hypothesis VV's own
already-disclosed, previously-SPECULATIVE explanation for its own
validation-block power failure -- "USD/JPY's own recent extreme moves
increasingly trace to pair-specific dynamics (BoJ policy, intervention)
rather than broad cross-asset risk-off episodes that would coincide with
elevated VIX" (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_VV_RESULTS.md`) --
actually hold up against REAL, PRIMARY intervention data?

New primary source, never before used on this project: FRED's own
`JPINTDUSDJPY` series ("Japan Intervention: Japanese Bank purchases of
USD against JPY", daily, 1991-04-01 to present, sourced from Japan's
Ministry of Finance's own official intervention data) -- a genuinely
obscure series most retail FX research never touches, freely downloadable
via FRED's own standard public CSV endpoint, no key needed. Verified
accessible and inspected directly before use: only 15 non-zero
(genuine intervention) days exist in the entire 2008-2024 window,
confirming this dataset is far too thin on its own for a standalone
formal hypothesis (matching this project's own already-documented
Treasury-auction-data power-limitation precedent) -- but it is exactly
the right size and shape to CROSS-CHECK an already-closed result's own
disclosed explanation, not to be tested as new evidence on its own.

This is a diagnostic, not a re-test of Hypothesis L or VV -- neither
hypothesis's own frozen disposition is affected (RESEARCH_RULES.md 0.7/0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
import requests

from scripts.phase5_hypothesis_fxgold_usdjpy_l_extreme_move_reversal import (
    DEV_END, DEV_START, PCTILE_THRESHOLD, VAL_END, VAL_START, build_daily_returns,
)
from scripts.usdjpy_vix_regime_directional_interaction_evidence_gathering import load_vix, vix_on_or_before

FRED_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=JPINTDUSDJPY"
CACHE_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_jpintdusdjpy.csv"


def load_intervention_dates() -> pd.DatetimeIndex:
    if not CACHE_PATH.exists():
        resp = requests.get(FRED_URL, timeout=25)
        resp.raise_for_status()
        CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
        CACHE_PATH.write_bytes(resp.content)
    df = pd.read_csv(CACHE_PATH)
    df.columns = ["date", "value"]
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    nonzero = df[(df["value"].notna()) & (df["value"] != 0)]
    return pd.DatetimeIndex(pd.to_datetime(nonzero["date"]))


def main():
    print("=" * 78)
    print("Cross-check: Hypothesis VV's own disclosed 'pair-specific intervention "
          "dynamics' explanation, vs. real primary intervention data")
    print("=" * 78)

    print("\nLoading FRED JPINTDUSDJPY (Japan MoF intervention data)...")
    interventions = load_intervention_dates()
    print(f"Total non-zero intervention days, full history: {len(interventions)}")

    print("\nLoading VIX (dev-frozen median already established at 17.36)...")
    vix = load_vix()
    dev_vix_values = vix[(vix.index >= pd.Timestamp(DEV_START)) & (vix.index <= pd.Timestamp(DEV_END))]
    median_vix = float(dev_vix_values.median())
    print(f"Dev-block median VIX (frozen threshold, consistent with VV's own construction): {median_vix:.2f}")

    print(f"\nLoading USD/JPY daily returns, {DEV_START} -> {VAL_END}...")
    full_daily = build_daily_returns(DEV_START, VAL_END)

    dev_daily = full_daily[(full_daily["date_only"] >= pd.Timestamp(DEV_START)) &
                            (full_daily["date_only"] <= pd.Timestamp(DEV_END))]
    threshold = np.percentile(dev_daily["daily_ret"].abs(), PCTILE_THRESHOLD)
    print(f"Extreme-move threshold (frozen from dev block, {PCTILE_THRESHOLD}th percentile): {threshold:.5f}")

    for label, start, end in [("DEVELOPMENT (2008-2021)", DEV_START, DEV_END),
                               ("VALIDATION (2022-2024)", VAL_START, VAL_END)]:
        block = full_daily[(full_daily["date_only"] >= pd.Timestamp(start)) &
                            (full_daily["date_only"] <= pd.Timestamp(end))]
        extreme = block[block["daily_ret"].abs() > threshold].copy()
        extreme["vix"] = extreme["date_only"].apply(lambda d: vix_on_or_before(vix, d))
        extreme = extreme.dropna(subset=["vix"])

        # An extreme-move day is flagged as "intervention-linked" if it falls within
        # a +/-2-calendar-day window of a confirmed FRED intervention date -- a
        # deliberately generous window to account for reporting-vs-market-effect
        # timing slack, disclosed explicitly as a design choice, not tuned post hoc.
        window = pd.Timedelta(days=2)
        extreme["intervention_linked"] = extreme["date_only"].apply(
            lambda d: bool(((interventions >= d - window) & (interventions <= d + window)).any())
        )

        n_total = len(extreme)
        n_intervention = int(extreme["intervention_linked"].sum())
        n_high_vix = int((extreme["vix"] >= median_vix).sum())
        n_intervention_high_vix = int((extreme["intervention_linked"] & (extreme["vix"] >= median_vix)).sum())
        n_intervention_low_vix = int((extreme["intervention_linked"] & (extreme["vix"] < median_vix)).sum())

        print(f"\n{'-'*70}\n{label}\n{'-'*70}")
        print(f"  Total extreme-move days: {n_total}")
        print(f"  ...of which intervention-linked (within +/-2 days of a confirmed "
              f"MoF intervention): {n_intervention} ({100*n_intervention/n_total:.1f}%)" if n_total else "  n/a")
        print(f"  ...of which high-VIX regime: {n_high_vix} ({100*n_high_vix/n_total:.1f}%)" if n_total else "")
        if n_intervention:
            print(f"  Of the {n_intervention} intervention-linked extreme-move days: "
                  f"{n_intervention_high_vix} occurred in HIGH-VIX regime, "
                  f"{n_intervention_low_vix} occurred in LOW-VIX regime")
        if n_intervention:
            print("  Intervention-linked dates:")
            for d in extreme.loc[extreme["intervention_linked"], "date_only"]:
                v = extreme.loc[extreme["date_only"] == d, "vix"].iloc[0]
                regime = "HIGH" if v >= median_vix else "low"
                print(f"    {d.date()}  VIX={v:.1f} ({regime}-VIX)")

    print(f"\n{'='*78}")
    print("Interpretation: this directly tests VV's own disclosed speculation that "
          "recent extreme-move days trace to pair-specific (BoJ/intervention) "
          "dynamics rather than broad-market VIX-correlated risk-off episodes.")
    print("Budget-free diagnostic -- does not reopen Hypothesis L or VV (RESEARCH_RULES.md 0.7/0.20).")


if __name__ == "__main__":
    main()
