"""FX & XAU/USD track, GBP/USD Phase 5 -- Hypothesis J: FOMC-vs-NFP direct
magnitude comparison.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_J_PREREGISTRATION.md`. Third and
final leg of the replication with USD/JPY-P and EUR/USD-J -- both calendars
are pair-agnostic, no new data needed.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.fx_corpus import load_range, resample
from engine.fxgold_gbpusd_variant_budget import log_trial

ALPHA = 0.05
SYMBOL = "gbpusd"
BLOCK_SIZE = 5
FOMC_CSV = "data/external_macro/fomc_meeting_dates.csv"
NFP_CSV = "data/external_macro/nfp_release_dates.csv"

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_daily(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["open", "close"]).reset_index(drop=True)
    return daily[["date_only", "open", "close"]]


def two_day_reactions_for_dates(daily: pd.DataFrame, event_dates: set) -> list:
    dates = daily["date_only"].tolist()
    opens = daily["open"].to_numpy()
    closes = daily["close"].to_numpy()
    n = len(daily)
    vals = []
    for i in range(n - 2):
        d0 = pd.Timestamp(dates[i]).normalize()
        if d0 in event_dates:
            vals.append(abs(np.log(closes[i + 2]) - np.log(opens[i])))
    return vals


def run_gate(daily: pd.DataFrame, fomc_dates: set, nfp_dates: set, label: str):
    fomc_vals = two_day_reactions_for_dates(daily, fomc_dates)
    nfp_vals = two_day_reactions_for_dates(daily, nfp_dates)

    res = block_bootstrap_difference(
        fomc_vals, nfp_vals, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=5000, seed=0,
    )
    print(f"\n--- {label} ---")
    print(f"  FOMC days: n={len(fomc_vals)}, mean |2d reaction|={np.mean(fomc_vals):.6f}")
    print(f"  NFP days: n={len(nfp_vals)}, mean |2d reaction|={np.mean(nfp_vals):.6f}")
    print(f"  Difference (FOMC - NFP): {res.point_estimate:+.6f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")
    return res


def main():
    fomc = pd.read_csv(FOMC_CSV)
    fomc["date"] = pd.to_datetime(fomc["fomc_statement_date"]).dt.normalize()
    nfp = pd.read_csv(NFP_CSV)
    nfp["date"] = pd.to_datetime(nfp["release_date"]).dt.normalize()

    overlap = set(fomc["date"]) & set(nfp["date"])
    print(f"FOMC calendar: {len(fomc)} meetings. NFP calendar: {len(nfp)} releases. "
          f"Overlap (excluded from both groups): {len(overlap)}")
    fomc_dates_all = set(fomc["date"]) - overlap
    nfp_dates_all = set(nfp["date"]) - overlap

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_daily = build_daily(DEV_START, DEV_END)
    dev_fomc = {d for d in fomc_dates_all if pd.Timestamp(DEV_START) <= d <= pd.Timestamp(DEV_END)}
    dev_nfp = {d for d in nfp_dates_all if pd.Timestamp(DEV_START) <= d <= pd.Timestamp(DEV_END)}
    dev_res = run_gate(dev_daily, dev_fomc, dev_nfp, "Development 2008-2021")

    gate1_significant = dev_res.p_value < ALPHA
    gate1_correctly_signed = dev_res.point_estimate > 0
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(positive)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2022-2024), reported regardless of Gate 1 for transparency")
    print("=" * 78)
    val_daily = build_daily(VAL_START, VAL_END)
    val_fomc = {d for d in fomc_dates_all if pd.Timestamp(VAL_START) <= d <= pd.Timestamp(VAL_END)}
    val_nfp = {d for d in nfp_dates_all if pd.Timestamp(VAL_START) <= d <= pd.Timestamp(VAL_END)}
    val_res = run_gate(val_daily, val_fomc, val_nfp, "Validation 2022-2024")

    gate2_significant = val_res.p_value < ALPHA
    gate2_correctly_signed = val_res.point_estimate > 0
    gate2_pass = gate2_significant and gate2_correctly_signed
    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(positive)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_GBPUSD_J RESULT: FOMC-vs-NFP direct magnitude comparison")
    print("=" * 78)
    print(f"Dev:  diff={dev_res.point_estimate:+.6f}, p={dev_res.p_value:.4f}")
    print(f"Val:  diff={val_res.point_estimate:+.6f}, p={val_res.p_value:.4f}")
    print(f"=== DECISION: FXGOLD_GBPUSD_J {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    dev_fomc_vals = two_day_reactions_for_dates(dev_daily, dev_fomc)
    dev_nfp_vals = two_day_reactions_for_dates(dev_daily, dev_nfp)
    trial = log_trial(
        hypothesis_id="FXGOLD_GBPUSD_J_fomc_vs_nfp_magnitude",
        description="FOMC meeting day (all tiers) vs NFP release day, |2-day price reaction|, "
                    "block_bootstrap_difference -- third/final leg of the replication with USDJPY-P/EURUSD-J, "
                    "fully reuses already-owned calendars, raw-edge test",
        parameters={
            "alpha": ALPHA, "predicted_sign": "positive", "block_size": BLOCK_SIZE,
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="2008-2021 development block",
        phase="5",
        n_bets=len(dev_fomc_vals) + len(dev_nfp_vals),
        sharpe_ratio=None,
        return_series=dev_fomc_vals + dev_nfp_vals,
        return_series_horizon="2d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
