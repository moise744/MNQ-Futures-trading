"""FX & XAU/USD track, GBP/USD Phase 5 -- Hypothesis G: XAU/USD (gold)
prior-day return as a leading indicator, shared dollar-weakness/
risk-sentiment channel -- third and final leg of this replication
(USD/JPY Hypothesis K, EUR/USD Hypothesis G).

Executed EXACTLY as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_G_PREREGISTRATION.md`, predicted
sign POSITIVE (GBP/USD's own USD-per-GBP quoting convention).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import engine.xauusd_corpus as xau_corpus
from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample
from engine.fxgold_gbpusd_variant_budget import log_trial

ALPHA = 0.05
SYMBOL = "gbpusd"
HORIZONS = {"1d": 1, "5d": 5, "10d": 10}
PRIMARY_HORIZON = "1d"

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_panel(start: str, end: str) -> pd.DataFrame:
    gold_minute = xau_corpus.load_range(start, end)
    gold_daily = xau_corpus.resample(gold_minute, "1D")
    gold_daily["date_only"] = pd.to_datetime(gold_daily["timestamp"]).dt.date
    gold_daily = gold_daily.sort_values("date_only").reset_index(drop=True)
    gold_close = gold_daily["close"].to_numpy()
    gold_log = np.log(gold_close)
    gold_daily["gold_ret"] = np.r_[[np.nan], gold_log[1:] - gold_log[:-1]]

    fx_minute = load_range(SYMBOL, start, end)
    fx_daily = resample(fx_minute, "1D")
    fx_daily["date_only"] = pd.to_datetime(fx_daily["timestamp"]).dt.date

    panel = fx_daily[["date_only", "close"]].merge(
        gold_daily[["date_only", "gold_ret"]], on="date_only", how="inner"
    )
    panel = panel.sort_values("date_only").reset_index(drop=True)
    panel = panel.dropna(subset=["gold_ret", "close"])

    close_arr = panel["close"].to_numpy()
    log_close = np.log(close_arr)
    for label, h in HORIZONS.items():
        panel[f"fwd_ret_{label}"] = np.r_[log_close[h:] - log_close[:-h], [np.nan] * h]
    return panel


def run_gate(panel: pd.DataFrame, label: str) -> dict:
    results = {}
    print(f"\n--- {label} ---")
    for hlabel, h in HORIZONS.items():
        col = f"fwd_ret_{hlabel}"
        sub = panel.dropna(subset=[col, "gold_ret"])
        res = block_bootstrap_correlation(
            sub["gold_ret"].tolist(), sub[col].tolist(),
            block_size=max(h, 1), n_bootstrap=5000, seed=0,
        )
        results[hlabel] = (res, sub)
        marker = " <== PRIMARY" if hlabel == PRIMARY_HORIZON else ""
        print(f"  {hlabel}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]{marker}")
    return results


def main():
    print("Loading XAU/USD (gold) and GBP/USD daily closes...")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_panel = build_panel(DEV_START, DEV_END)
    print(f"  {len(dev_panel)} matched days")
    dev_results = run_gate(dev_panel, "Development 2008-2021")

    primary_res, primary_sub = dev_results[PRIMARY_HORIZON]
    gate1_significant = primary_res.p_value < ALPHA
    gate1_correctly_signed = primary_res.point_estimate > 0  # predicted POSITIVE
    gate1_pass = gate1_significant and gate1_correctly_signed

    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(positive)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2022-2024), reported regardless of Gate 1 for transparency")
    print("=" * 78)
    val_panel = build_panel(VAL_START, VAL_END)
    print(f"  {len(val_panel)} matched days")
    val_results = run_gate(val_panel, "Validation 2022-2024")

    val_primary_res, val_primary_sub = val_results[PRIMARY_HORIZON]
    gate2_significant = val_primary_res.p_value < ALPHA
    gate2_correctly_signed = val_primary_res.point_estimate > 0
    gate2_pass = gate2_significant and gate2_correctly_signed

    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(positive)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_GBPUSD_G RESULT: gold prior-day return -> 1d forward GBP/USD log return")
    print("=" * 78)
    print(f"Dev:  n={primary_res.n_observations}, r={primary_res.point_estimate:+.4f}, p={primary_res.p_value:.4f}")
    print(f"Val:  n={val_primary_res.n_observations}, r={val_primary_res.point_estimate:+.4f}, "
          f"p={val_primary_res.p_value:.4f}")
    print(f"=== DECISION: FXGOLD_GBPUSD_G {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="FXGOLD_GBPUSD_G_gold_leadlag_risk_sentiment",
        description="Gold (XAU/USD) prior-day log return vs 1-day forward GBP/USD log return -- shared "
                    "dollar-weakness/risk-sentiment lead-lag channel, third/final leg of this replication "
                    "(USD/JPY Hypothesis K, EUR/USD Hypothesis G), raw-edge test",
        parameters={
            "alpha": ALPHA, "primary_horizon": PRIMARY_HORIZON, "predicted_sign": "positive",
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="2008-2021 development block",
        phase="5",
        n_bets=primary_res.n_observations,
        sharpe_ratio=None,
        return_series=primary_sub[f"fwd_ret_{PRIMARY_HORIZON}"].tolist(),
        return_series_horizon=PRIMARY_HORIZON,
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
