"""Phase 5 -- Hypothesis III: VIX spike exhaustion / next-day reversion on
MNQ. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_III_PREREGISTRATION.md`. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.deflated_sharpe import sharpe_ratio
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
SPIKE_QUANTILE = 0.90
MATERIALITY_FLOOR = 2.0
VIX_PATH = Path(__file__).resolve().parent / ".." / "data" / "external_macro" / "fred_vixcls.csv"


def load_vix() -> pd.Series:
    d = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")["VIXCLS"], errors="coerce").dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def build_merged(start: date, end: date) -> pd.DataFrame:
    minute = load_continuous_front_month(start=start, end=end, roll_adjust=True)
    daily = minute.resample("1D").agg({"close": "last"}).dropna().reset_index()
    daily.columns = ["date", "close"]
    if daily["date"].dt.tz is None:
        daily["date"] = daily["date"].dt.tz_localize("UTC")
    daily["date"] = daily["date"].dt.normalize()

    vix = load_vix()
    vix_df = vix.to_frame(name="vix")
    vix_df["date"] = vix_df.index.normalize()

    merged = pd.merge(daily, vix_df[["date", "vix"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["vix_pct_change"] = merged["vix"].pct_change()
    merged["mnq_next_return"] = merged["close"].shift(-1) - merged["close"]
    return merged


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    dev = build_merged(DEV_START, DEV_END)
    threshold = dev["vix_pct_change"].quantile(SPIKE_QUANTILE)
    print(f"Frozen spike threshold ({SPIKE_QUANTILE*100:.0f}th pctile of dev-block VIX %% change): {threshold:.4f}")

    dev_spikes = dev[dev["vix_pct_change"] >= threshold].dropna(subset=["mnq_next_return"])
    print(f"\n{'='*70}\nGATE 1/2 -- DEV BLOCK (n={len(dev_spikes)})\n{'='*70}")
    dev_boot = block_bootstrap_mean(dev_spikes["mnq_next_return"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
    dev_sr = sharpe_ratio(dev_spikes["mnq_next_return"].tolist())
    print(f"  mean next-day return={dev_boot.point_estimate:+.4f} pts  p={dev_boot.p_value:.4f}  Sharpe={dev_sr:+.4f}  "
          f"vs floor {MATERIALITY_FLOOR}: {'CLEARS' if dev_boot.point_estimate > MATERIALITY_FLOOR else 'short'}")

    gate1_pass = dev_boot.significant_at_05 and dev_boot.point_estimate > 0
    gate2_pass = dev_boot.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev mean > 0, significant): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_spikes = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block, frozen threshold)")
        validation = build_merged(VALID_START, VALID_END)
        valid_spikes = validation[validation["vix_pct_change"] >= threshold].dropna(subset=["mnq_next_return"])
        print(f"\n{'='*70}\nGATE 3 -- VALIDATION BLOCK (2024, n={len(valid_spikes)})\n{'='*70}")
        if len(valid_spikes) >= 5:
            valid_boot = block_bootstrap_mean(valid_spikes["mnq_next_return"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
            valid_sr = sharpe_ratio(valid_spikes["mnq_next_return"].tolist())
            print(f"  mean next-day return={valid_boot.point_estimate:+.4f} pts  p={valid_boot.p_value:.4f}  Sharpe={valid_sr:+.4f}  "
                  f"vs floor {MATERIALITY_FLOOR}: {'CLEARS' if valid_boot.point_estimate > MATERIALITY_FLOOR else 'short'}")
            gate3_pass = valid_boot.significant_at_05 and valid_boot.point_estimate > 0
            print(f"\nGate 3 (validation mean > 0, significant): {'PASS' if gate3_pass else 'FAIL'}")
        else:
            print(f"  Too few qualifying validation-block spikes (n={len(valid_spikes)}) to test meaningfully.")
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = (valid_spikes["mnq_next_return"].tolist() if valid_spikes is not None and len(valid_spikes) > 0
                      else dev_spikes["mnq_next_return"].tolist())
    trial = log_trial(
        hypothesis_id="H_III_vix_spike_exhaustion_reversion_mnq",
        description="VIX spike exhaustion/next-day reversion on MNQ -- forward-looking (day i spike predicts "
                    "day i+1 MNQ return), distinct from the tautological same-day VIX-MNQ relationship. "
                    "Mechanism: forced/mechanical selling during acute fear spikes overshoots, creating a "
                    "next-day reversion once panic-driven flow is exhausted.",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "spike_quantile": SPIKE_QUANTILE, "frozen_threshold": float(threshold)},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=len(dev_spikes) if valid_spikes is None else len(dev_spikes) + len(valid_spikes),
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="1_day_forward",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
