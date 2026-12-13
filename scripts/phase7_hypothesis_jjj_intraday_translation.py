"""Phase 7 -- Hypothesis JJJ intraday-harvesting investigation. Tests
whether JJJ's own dollar-strength edge can be captured ENTIRELY within a
single MNQ trading day (RTH open to RTH close, zero overnight exposure),
directly answering RESEARCH_RULES.md 0.23's MNQ-specific intraday-deployment
question -- mirrors the same kind of Stage 2 execution-layer research
already done for H_S (its own day-5 intraday exit overlay investigation),
NOT logged against the variant budget.

Construction: JJJ's original signal used TODAY's own dollar_change (only
fully known at today's own close) to predict TODAY's full-day MNQ return
(prior close -> today's close) -- an overnight-exposed construction. This
tests a genuinely different, intraday-only translation: does YESTERDAY's
already-fully-known dollar_change (available before today's session even
opens) predict TODAY's RTH-only return (RTH open -> RTH close)? If real,
this would be capturable with zero overnight exposure -- enter at RTH
open, exit at RTH close, same day.
"""
from __future__ import annotations

from datetime import date, time
from pathlib import Path

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.deflated_sharpe import sharpe_ratio
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
RTH_START = time(9, 30)
RTH_END = time(16, 0)
MATERIALITY_FLOOR = 2.0
DOLLAR_PATH = Path(__file__).resolve().parent / ".." / "data" / "external_macro" / "fred_dtwexbgs.csv"


def load_dollar() -> pd.Series:
    d = pd.read_csv(DOLLAR_PATH, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")["DTWEXBGS"], errors="coerce").dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def compute_rth_daily(minute: pd.DataFrame) -> pd.DataFrame:
    m = minute.copy()
    ny_index = m.index.tz_convert("America/New_York")
    m["ny_date"] = ny_index.date
    m["ny_time"] = ny_index.time
    rth = m[(m["ny_time"] >= RTH_START) & (m["ny_time"] < RTH_END)]
    daily = rth.groupby("ny_date").agg(rth_open=("open", "first"), rth_close=("close", "last"),
                                        n_bars=("close", "size"))
    daily = daily[daily["n_bars"] >= 30].reset_index().rename(columns={"ny_date": "date"})
    daily["rth_return"] = daily["rth_close"] - daily["rth_open"]
    daily["date"] = pd.to_datetime(daily["date"]).dt.tz_localize("UTC")
    return daily[["date", "rth_return"]]


def build_dataset(start: date, end: date) -> pd.DataFrame:
    minute = load_continuous_front_month(start=start, end=end, roll_adjust=True)
    rth_daily = compute_rth_daily(minute)

    dollar = load_dollar()
    d_df = dollar.to_frame(name="dollar")
    d_df["date"] = d_df.index.normalize()
    d_df["dollar_change"] = d_df["dollar"].diff()
    # LAGGED by one day: yesterday's already-fully-known dollar_change predicts TODAY's RTH return
    d_df["dollar_change_lag1"] = d_df["dollar_change"].shift(1)

    merged = pd.merge(rth_daily, d_df[["date", "dollar_change_lag1"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    return merged.dropna(subset=["dollar_change_lag1", "rth_return"]).reset_index(drop=True)


def test_block(data: pd.DataFrame, label: str):
    print(f"\n{'='*70}\n{label} (n={len(data)})\n{'='*70}")
    corr = block_bootstrap_correlation(data["dollar_change_lag1"].tolist(), data["rth_return"].tolist(),
                                        block_size=1, n_bootstrap=2000, seed=0)
    print(f"  r={corr.point_estimate:+.4f}  CI=[{corr.ci_low:+.4f},{corr.ci_high:+.4f}]  p={corr.p_value:.4f}")
    trade_side = -np.sign(data["dollar_change_lag1"])
    signed = trade_side * data["rth_return"]
    gate2 = block_bootstrap_mean(signed.tolist(), block_size=1, n_bootstrap=2000, seed=0)
    sr = sharpe_ratio(signed.tolist())
    print(f"  mean edge={gate2.point_estimate:+.4f} pts  p={gate2.p_value:.4f}  Sharpe={sr:+.4f}  "
          f"vs floor {MATERIALITY_FLOOR}: {'CLEARS' if gate2.point_estimate > MATERIALITY_FLOOR else 'short'}")
    return corr, gate2


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    dev = build_dataset(DEV_START, DEV_END)
    dev_corr, dev_gate2 = test_block(dev, "INTRADAY TRANSLATION -- DEV BLOCK (RTH-only return, lagged signal)")

    print(f"\nVALIDATION BLOCK: {VALID_START} -> {VALID_END}")
    validation = build_dataset(VALID_START, VALID_END)
    valid_corr, valid_gate2 = test_block(validation, "INTRADAY TRANSLATION -- VALIDATION BLOCK (2024)")

    print("\n" + "=" * 70)
    print("COMPARISON: original (overnight-exposed) vs intraday-only translation")
    print("=" * 70)
    print("  Original JJJ (full-day, same-day signal): dev r=-0.2991 p=0.0000 | valid r=-0.1793 p=0.0060")
    print(f"  Intraday translation (RTH-only, lagged):  dev r={dev_corr.point_estimate:+.4f} p={dev_corr.p_value:.4f} | "
          f"valid r={valid_corr.point_estimate:+.4f} p={valid_corr.p_value:.4f}")


if __name__ == "__main__":
    main()
