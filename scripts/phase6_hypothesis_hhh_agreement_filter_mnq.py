"""Phase 6 -- Hypothesis HHH: breakeven + real-yield agreement filter on
MNQ (the FINAL trial in the 85-trial MNQ variant budget). Implements
EXACTLY the frozen pre-registration in
`reports/PHASE6_HYPOTHESIS_HHH_PREREGISTRATION.md`. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.deflated_sharpe import sharpe_ratio
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean
from engine.variant_budget import log_trial

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
FIXED_THRESHOLD = 0.0300
MATERIALITY_FLOOR = 2.0
DGS10_PATH = Path(__file__).resolve().parent / ".." / "data" / "external_macro" / "fred_dgs10.csv"
DFII10_PATH = Path(__file__).resolve().parent / ".." / "data" / "external_macro" / "fred_dfii10.csv"


def load_fred(path: Path, col: str) -> pd.Series:
    d = pd.read_csv(path, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")[col], errors="coerce").ffill().dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def build_dataset(start: date, end: date) -> pd.DataFrame:
    minute = load_continuous_front_month(start=start, end=end, roll_adjust=True)
    daily = minute.resample("1D").agg({"close": "last"}).dropna().reset_index()
    daily.columns = ["date", "close"]
    if daily["date"].dt.tz is None:
        daily["date"] = daily["date"].dt.tz_localize("UTC")
    daily["date"] = daily["date"].dt.normalize()

    dgs10 = load_fred(DGS10_PATH, "DGS10").resample("D").last().dropna()
    dfii10 = load_fred(DFII10_PATH, "DFII10").resample("D").last().dropna()
    dgs10_df = dgs10.to_frame(); dgs10_df["date"] = dgs10_df.index.normalize()
    dfii10_df = dfii10.to_frame(); dfii10_df["date"] = dfii10_df.index.normalize()

    merged = pd.merge(daily, dgs10_df[["date", "DGS10"]], on="date", how="inner")
    merged = pd.merge(merged, dfii10_df[["date", "DFII10"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["breakeven"] = merged["DGS10"] - merged["DFII10"]
    merged["breakeven_change"] = merged["breakeven"].diff()
    merged["dfii10_change"] = merged["DFII10"].diff()
    merged["mnq_return"] = merged["close"].diff()
    valid = merged.dropna(subset=["breakeven_change", "dfii10_change", "mnq_return"]).reset_index(drop=True)

    be_dir = np.sign(valid["breakeven_change"])
    ry_dir = -np.sign(valid["dfii10_change"])
    qualifies = (valid["breakeven_change"].abs() >= FIXED_THRESHOLD) & (be_dir == ry_dir) & (be_dir != 0)
    subset = valid[qualifies].copy()
    subset["trade_side"] = be_dir[qualifies]
    return subset.sort_values("date").reset_index(drop=True)


def test_block(data: pd.DataFrame, label: str):
    print(f"\n{'='*70}\n{label} (n={len(data)})\n{'='*70}")
    if len(data) < 10:
        print("  Too few qualifying days to test meaningfully.")
        return None, None, None
    corr = block_bootstrap_correlation(data["breakeven_change"].tolist(), data["mnq_return"].tolist(),
                                        block_size=1, n_bootstrap=2000, seed=0)
    print(f"  r={corr.point_estimate:+.4f}  CI=[{corr.ci_low:+.4f},{corr.ci_high:+.4f}]  p={corr.p_value:.4f}")
    signed = data["trade_side"] * data["mnq_return"]
    gate2 = block_bootstrap_mean(signed.tolist(), block_size=1, n_bootstrap=2000, seed=0)
    sr = sharpe_ratio(signed.tolist())
    print(f"  mean edge={gate2.point_estimate:+.4f} pts  p={gate2.p_value:.4f}  Sharpe={sr:+.4f}  "
          f"vs floor {MATERIALITY_FLOOR}: {'CLEARS' if gate2.point_estimate > MATERIALITY_FLOOR else 'short'}")
    return corr, gate2, signed


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    dev = build_dataset(DEV_START, DEV_END)
    print(f"Agreement-filtered qualifying days (dev): n={len(dev)}")
    dev_corr, dev_gate2, dev_signed = test_block(dev, "GATE 1/2 -- DEV BLOCK")

    gate1_pass = dev_corr is not None and dev_corr.significant_at_05 and dev_corr.point_estimate > 0
    gate2_pass = dev_gate2 is not None and dev_gate2.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev correlation): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_signed = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block)")
        validation = build_dataset(VALID_START, VALID_END)
        print(f"Agreement-filtered qualifying days (validation): n={len(validation)}")
        valid_corr, valid_gate2, valid_signed = test_block(validation, "GATE 3 -- VALIDATION BLOCK (2024, untouched)")
        gate3_pass = valid_corr is not None and valid_corr.significant_at_05 and valid_corr.point_estimate > 0
        print(f"\nGate 3 (validation correlation): {'PASS' if gate3_pass else 'FAIL'}")
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = (valid_signed.tolist() if valid_signed is not None
                      else (dev_signed.tolist() if dev_signed is not None else [0.0, 0.0, 0.0]))
    trial = log_trial(
        hypothesis_id="H_HHH_breakeven_realyield_agreement_mnq",
        description="Breakeven (FFF) + raw real-yield (GGG) agreement filter on MNQ -- final trial in the "
                    "85-trial MNQ budget, tests whether requiring both rates-channel proxies to agree "
                    "concentrates the effect where either alone fell short on validation",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "fixed_threshold": FIXED_THRESHOLD},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="6",
        n_bets=len(dev) if valid_signed is None else len(dev) + len(valid_signed),
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="1_day",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
