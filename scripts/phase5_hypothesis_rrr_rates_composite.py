"""Phase 5 -- Hypothesis RRR: combined rates-channel composite (breakeven
+ real yield, continuous z-scored average, not a binary agreement
filter like HHH). Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_RRR_PREREGISTRATION.md`. Gate 2 uses a
GENUINELY SEQUENTIAL (non-overlapping) trade sample from the start.
This is the MNQ track's last remaining variant-budget trial. Nothing
here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean
from engine.variant_budget import log_trial

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 2.0
HOLD_DAYS = 1
DGS10_PATH = Path(__file__).resolve().parent / ".." / "data" / "external_macro" / "fred_dgs10.csv"
DFII10_PATH = Path(__file__).resolve().parent / ".." / "data" / "external_macro" / "fred_dfii10.csv"


def load_fred(path: Path, col: str) -> pd.Series:
    d = pd.read_csv(path, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")[col], errors="coerce").dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def build_raw(start: date, end: date) -> pd.DataFrame:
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
    dfii_df = dfii10.to_frame(name="dfii10")
    dfii_df["date"] = dfii_df.index.normalize()

    merged = pd.merge(daily, be_df[["date", "breakeven"]], on="date", how="inner")
    merged = pd.merge(merged, dfii_df[["date", "dfii10"]], on="date", how="inner")
    merged = merged.sort_values("date").reset_index(drop=True)
    merged["breakeven_change"] = merged["breakeven"].diff()
    merged["real_yield_bullish"] = -merged["dfii10"].diff()
    merged["mnq_return"] = merged["close"].diff()
    return merged.dropna(subset=["breakeven_change", "real_yield_bullish", "mnq_return"]).reset_index(drop=True)


def sequential_trades(data: pd.DataFrame, threshold: float) -> list[float]:
    trades = []
    last_exit_idx = -np.inf
    for idx, row in data.iterrows():
        if row["composite"] < threshold:
            continue
        if idx < last_exit_idx + HOLD_DAYS:
            continue
        exit_idx = idx + HOLD_DAYS
        if exit_idx >= len(data):
            continue
        entry_close = row["close"]
        exit_close = data.iloc[exit_idx]["close"]
        trades.append(exit_close - entry_close)  # LONG MNQ
        last_exit_idx = exit_idx
    return trades


def test_block(data: pd.DataFrame, threshold: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    subset = data[data["composite"] >= threshold].reset_index(drop=True)
    print(f"  Qualifying days (pooled count, for reference): n={len(subset)}, threshold={threshold:.4f}")
    corr = block_bootstrap_correlation(subset["composite"].tolist(), subset["mnq_return"].tolist(),
                                        block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate 1 correlation (composite vs. mnq_return, predicted POSITIVE): "
          f"r={corr.point_estimate:+.4f}  p={corr.p_value:.4f}")

    seq = sequential_trades(data.reset_index(drop=True), threshold)
    print(f"  Sequential (non-overlapping) trade count: n={len(seq)}")
    if len(seq) >= 5:
        gate2 = block_bootstrap_mean(seq, block_size=1, n_bootstrap=2000, seed=0)
        print(f"  Gate 2 (SEQUENTIAL): mean={gate2.point_estimate:+.4f}  p={gate2.p_value:.4f}  "
              f"vs floor {MATERIALITY_FLOOR}: {'CLEARS' if gate2.point_estimate > MATERIALITY_FLOOR else 'short'}")
    else:
        gate2 = None
        print("  Too few sequential trades to test meaningfully.")
    return corr, gate2, seq


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    dev = build_raw(DEV_START, DEV_END)

    # Freeze z-score parameters on the dev block only.
    be_mean, be_std = dev["breakeven_change"].mean(), dev["breakeven_change"].std()
    ry_mean, ry_std = dev["real_yield_bullish"].mean(), dev["real_yield_bullish"].std()
    print(f"Frozen z-score params: breakeven_change mean={be_mean:.4f} std={be_std:.4f}; "
          f"real_yield_bullish mean={ry_mean:.4f} std={ry_std:.4f}")

    def add_composite(df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()
        df["composite"] = (df["breakeven_change"] - be_mean) / be_std + (df["real_yield_bullish"] - ry_mean) / ry_std
        return df

    dev = add_composite(dev)
    threshold = dev["composite"].quantile(0.75)
    print(f"Frozen top-quartile composite threshold (dev block): {threshold:.4f}")

    dev_corr, dev_gate2, dev_seq = test_block(dev, threshold, "GATE 1/2 -- DEV BLOCK")

    gate1_pass = dev_corr.significant_at_05 and dev_corr.point_estimate > 0
    gate2_pass = dev_gate2 is not None and dev_gate2.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev correlation, predicted POSITIVE): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev SEQUENTIAL cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_seq = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block, frozen z-score params + threshold)")
        validation = add_composite(build_raw(VALID_START, VALID_END))
        valid_corr, valid_gate2, valid_seq = test_block(validation, threshold, "GATE 3 -- VALIDATION BLOCK (2024)")
        gate3_pass = valid_corr.significant_at_05 and valid_corr.point_estimate > 0
        print(f"\nGate 3 (validation correlation, predicted POSITIVE): {'PASS' if gate3_pass else 'FAIL'}")
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_seq if valid_seq is not None else dev_seq
    trial = log_trial(
        hypothesis_id="H_RRR_rates_composite_mnq",
        description="Combined rates-channel composite (z-scored breakeven_change + real_yield_bullish, "
                    "continuous not binary) for MNQ -- final MNQ trial this cycle, predicted POSITIVE "
                    "correlation, Gate 2 computed on a genuinely SEQUENTIAL non-overlapping trade sample",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "frozen_threshold": float(threshold),
                    "be_mean": float(be_mean), "be_std": float(be_std),
                    "ry_mean": float(ry_mean), "ry_std": float(ry_std)},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=len(dev_seq) if valid_seq is None else len(dev_seq) + len(valid_seq),
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="1_day_sequential",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")
    print("\n*** MNQ variant budget now fully exhausted (95/95) per this trial's own pre-registration. ***")


if __name__ == "__main__":
    main()
