"""Phase 5 -- Hypothesis LLL: WTI crude oil as an inflation/stagflation-
risk signal for MNQ. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_LLL_PREREGISTRATION.md`. Gate 2 uses a
GENUINELY SEQUENTIAL (non-overlapping) trade sample from the start,
matching H_S's own already-correct MIN_GAP methodology -- learning
directly from this session's own JJJ/H47 pooled-P&L correction. Nothing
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
MATERIALITY_FLOOR = 2.0
HOLD_DAYS = 1  # matches this session's own confirmed-optimal 1-day hold for daily macro signals
OIL_PATH = Path(__file__).resolve().parent / ".." / "data" / "external_macro" / "fred_dcoilwtico.csv"


def load_oil() -> pd.Series:
    d = pd.read_csv(OIL_PATH, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")["DCOILWTICO"], errors="coerce").dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def build_dataset(start: date, end: date) -> pd.DataFrame:
    minute = load_continuous_front_month(start=start, end=end, roll_adjust=True)
    daily = minute.resample("1D").agg({"close": "last"}).dropna().reset_index()
    daily.columns = ["date", "close"]
    if daily["date"].dt.tz is None:
        daily["date"] = daily["date"].dt.tz_localize("UTC")
    daily["date"] = daily["date"].dt.normalize()

    oil = load_oil()
    o_df = oil.to_frame(name="oil")
    o_df["date"] = o_df.index.normalize()

    merged = pd.merge(daily, o_df[["date", "oil"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["oil_change"] = merged["oil"].diff()
    merged["mnq_return"] = merged["close"].diff()
    return merged.dropna(subset=["oil_change", "mnq_return"]).reset_index(drop=True)


def sequential_trades(data: pd.DataFrame, threshold: float) -> list[float]:
    """Genuinely sequential (non-overlapping) trade sample -- matches
    H_S's own MIN_GAP methodology. A new trade is only taken once the
    prior selected trade would have already closed (HOLD_DAYS later)."""
    trades = []
    last_exit_idx = -np.inf
    for idx, row in data.iterrows():
        if abs(row["oil_change"]) < threshold:
            continue
        if idx < last_exit_idx + HOLD_DAYS:
            continue  # would overlap with the still-open prior position
        exit_idx = idx + HOLD_DAYS
        if exit_idx >= len(data):
            continue
        direction = -np.sign(row["oil_change"])
        entry_close = row["close"]
        exit_close = data.iloc[exit_idx]["close"]
        trades.append(direction * (exit_close - entry_close))
        last_exit_idx = exit_idx
    return trades


def test_block(data: pd.DataFrame, threshold: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    subset = data[data["oil_change"].abs() >= threshold].reset_index(drop=True)
    print(f"  Qualifying days (pooled count, for reference): n={len(subset)}")
    corr = block_bootstrap_correlation(subset["oil_change"].tolist(), subset["mnq_return"].tolist(),
                                        block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate 1 correlation: r={corr.point_estimate:+.4f}  p={corr.p_value:.4f}")

    seq = sequential_trades(data.reset_index(drop=True), threshold)
    print(f"  Sequential (non-overlapping) trade count: n={len(seq)}")
    if len(seq) >= 5:
        gate2 = block_bootstrap_mean(seq, block_size=1, n_bootstrap=2000, seed=0)
        sr = sharpe_ratio(seq)
        print(f"  Gate 2 (SEQUENTIAL): mean={gate2.point_estimate:+.4f}  p={gate2.p_value:.4f}  Sharpe={sr:+.4f}  "
              f"vs floor {MATERIALITY_FLOOR}: {'CLEARS' if gate2.point_estimate > MATERIALITY_FLOOR else 'short'}")
    else:
        gate2 = None
        print("  Too few sequential trades to test meaningfully.")
    return corr, gate2, seq


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    dev = build_dataset(DEV_START, DEV_END)
    threshold = dev["oil_change"].abs().quantile(0.75)
    print(f"Frozen top-quartile threshold (dev block): {threshold:.4f}")

    dev_corr, dev_gate2, dev_seq = test_block(dev, threshold, "GATE 1/2 -- DEV BLOCK")

    gate1_pass = dev_corr.significant_at_05 and dev_corr.point_estimate < 0
    gate2_pass = dev_gate2 is not None and dev_gate2.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev correlation, predicted NEGATIVE): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev SEQUENTIAL cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_seq = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block, frozen threshold)")
        validation = build_dataset(VALID_START, VALID_END)
        valid_corr, valid_gate2, valid_seq = test_block(validation, threshold, "GATE 3 -- VALIDATION BLOCK (2024)")
        gate3_pass = valid_corr.significant_at_05 and valid_corr.point_estimate < 0
        print(f"\nGate 3 (validation correlation, predicted NEGATIVE): {'PASS' if gate3_pass else 'FAIL'}")
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_seq if valid_seq is not None else dev_seq
    trial = log_trial(
        hypothesis_id="H_LLL_oil_inflation_mnq",
        description="WTI crude oil as inflation/stagflation-risk signal for MNQ -- predicted NEGATIVE "
                    "correlation, Gate 2 computed on a genuinely SEQUENTIAL (non-overlapping) trade sample "
                    "from the start, learning from this session's own JJJ/H47 pooled-P&L correction",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "frozen_threshold": float(threshold), "hold_days": HOLD_DAYS,
                    "gate2_methodology": "sequential_non_overlapping"},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=len(dev_seq) if valid_seq is None else len(dev_seq) + len(valid_seq),
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="1_day_sequential",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
