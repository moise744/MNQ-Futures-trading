"""Phase 5 -- Hypothesis FFF: breakeven-inflation effect, tested fresh on
MNQ. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_FFF_PREREGISTRATION.md`. Mechanism precedent
borrowed from XAU/USD's H43-H47, tested fresh per RESEARCH_RULES.md 0.12. Nothing
here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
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
FIXED_THRESHOLD = 0.0300  # H47's own frozen XAU/USD value, NOT re-derived here
MATERIALITY_FLOOR = 2.0   # MNQ track's own established round-trip cost floor (H_S/Hypothesis U precedent)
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
    breakeven = (dgs10 - dfii10).dropna().rename("breakeven")
    be_df = breakeven.to_frame()
    be_df["date"] = be_df.index.normalize()

    merged = pd.merge(daily, be_df[["date", "breakeven"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["breakeven_change"] = merged["breakeven"].diff()
    merged["mnq_return"] = merged["close"].diff()
    valid = merged.dropna(subset=["breakeven_change", "mnq_return"]).reset_index(drop=True)
    return valid[valid["breakeven_change"].abs() >= FIXED_THRESHOLD].sort_values("date").reset_index(drop=True)


def test_block(subset: pd.DataFrame, label: str):
    print(f"\n{'='*70}\n{label} (n={len(subset)})\n{'='*70}")
    corr = block_bootstrap_correlation(subset["breakeven_change"].tolist(), subset["mnq_return"].tolist(),
                                        block_size=1, n_bootstrap=2000, seed=0)
    print(f"  r={corr.point_estimate:+.4f}  CI=[{corr.ci_low:+.4f},{corr.ci_high:+.4f}]  p={corr.p_value:.4f}")
    trade_side = np.sign(subset["breakeven_change"])
    signed = trade_side * subset["mnq_return"]
    gate2 = block_bootstrap_mean(signed.tolist(), block_size=1, n_bootstrap=2000, seed=0)
    sr = sharpe_ratio(signed.tolist())
    print(f"  mean edge={gate2.point_estimate:+.4f} pts  p={gate2.p_value:.4f}  Sharpe={sr:+.4f}  "
          f"vs materiality floor {MATERIALITY_FLOOR}: {'CLEARS' if gate2.point_estimate > MATERIALITY_FLOOR else 'short'}")
    return corr, gate2, signed


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    dev = build_dataset(DEV_START, DEV_END)
    dev_corr, dev_gate2, dev_signed = test_block(dev, "GATE 1/2 -- DEV BLOCK")

    gate1_pass = dev_corr.significant_at_05 and dev_corr.point_estimate > 0
    gate2_pass = dev_gate2.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev correlation): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_signed = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print(f"\nDev gates passed -- proceeding to Gate 3 (validation block, the real test)")
        print(f"VALIDATION BLOCK: {VALID_START} -> {VALID_END}")
        validation = build_dataset(VALID_START, VALID_END)
        valid_corr, valid_gate2, valid_signed = test_block(validation, "GATE 3 -- VALIDATION BLOCK (2024, untouched)")
        gate3_pass = valid_corr.significant_at_05 and valid_corr.point_estimate > 0
        print(f"\nGate 3 (validation correlation): {'PASS' if gate3_pass else 'FAIL'}")
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched (avoids burning it on a dead candidate).")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_signed.tolist() if valid_signed is not None else dev_signed.tolist()
    trial = log_trial(
        hypothesis_id="H_FFF_breakeven_inflation_mnq",
        description="Breakeven-inflation effect (mechanism precedent from XAUUSD H43-H47), tested fresh on "
                    "MNQ with a proper dev(2020-2023)/validation(2024) split, fixed threshold (0.0300, not "
                    "re-derived) -- follows up on a diagnostic run that found a striking, non-beta-explained "
                    "correlation (r=+0.2259, p=0.0000) on the full unsplit 2020-2025 sample",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "fixed_threshold": FIXED_THRESHOLD},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=len(dev) if valid_signed is None else len(dev) + len(valid_signed),
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="1_day",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
