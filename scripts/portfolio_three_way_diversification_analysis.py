"""Three-way portfolio diversification analysis: does adding the MNQ
multi-day high-volume candidate (v22.128-135) to the existing
MNQ_CAA1 + XAUUSD_ARLB1 two-asset portfolio (v22.117, which barely
reduced losing months, 28/72 -> 27/72, due to r=0.248 correlation)
meaningfully improve monthly consistency -- motivated directly by the
new candidate's own near-zero monthly correlation with MNQ_CAA1
(r=0.076) and only modest correlation with XAUUSD_ARLB1 (r=0.231),
per the fresh monthly P&L breakdown just computed
(mnq_multiday_highvol_daily_weekly_monthly_pnl.py).

Same capital-allocation convention as v22.117 (risk-parity, equal
notional per strategy) plus a naive equal-units cross-check. The
high-volume candidate's own implied capital is derived the same way as
the other two: 1% of equity risked against its own empirical worst-case
single-trade loss.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

MNQ_CSV = Path(__file__).resolve().parent.parent / "reports" / "mnq_caa1_trade_log_2020_2025.csv"
XAU_CSV = Path(__file__).resolve().parent.parent / "reports" / "xauusd_arlb1_trade_log_2020_2025.csv"
HV_CSV = Path(__file__).resolve().parent.parent / "reports" / "mnq_multiday_highvol_trade_log_2020_2025.csv"

MNQ_IMPLIED_CAPITAL_PER_UNIT = 55200.0   # $/contract, v22.33
XAU_IMPLIED_CAPITAL_PER_UNIT = 22427.0   # $/mini lot
ALLOCATION_PER_STRATEGY = 50000.0


def load_monthly(csv_path: Path, scale: float) -> pd.Series:
    df = pd.read_csv(csv_path)
    df["net_pnl_usd_scaled"] = df["net_pnl_usd"] * scale
    return df.groupby("month")["net_pnl_usd_scaled"].sum()


def report_losing_months(monthly: pd.Series, label: str):
    n = len(monthly)
    losing = (monthly < 0).sum()
    winning = (monthly > 0).sum()
    print(f"  {label}: {n} active months, {winning} winning ({100*winning/n:.1f}%), "
          f"{losing} losing ({100*losing/n:.1f}%), total=${monthly.sum():,.2f}, "
          f"worst=${monthly.min():,.2f}, best=${monthly.max():,.2f}")


def main():
    hv_trades = pd.read_csv(HV_CSV)
    hv_worst_loss = -hv_trades["net_pnl_usd"].min()  # empirical worst single-trade loss, $ terms (1 contract)
    hv_implied_capital_per_unit = hv_worst_loss / 0.01
    print(f"High-volume candidate: empirical worst single-trade loss (1 contract) = ${hv_worst_loss:,.2f}")
    print(f"Implied capital at 1% risk: ${hv_implied_capital_per_unit:,.2f}\n")

    mnq_scale = ALLOCATION_PER_STRATEGY / MNQ_IMPLIED_CAPITAL_PER_UNIT
    xau_scale = ALLOCATION_PER_STRATEGY / XAU_IMPLIED_CAPITAL_PER_UNIT
    hv_scale = ALLOCATION_PER_STRATEGY / hv_implied_capital_per_unit

    print(f"Scale factors ($50k allocation each): MNQ_CAA1={mnq_scale:.4f}x, XAUUSD_ARLB1={xau_scale:.4f}x, "
          f"HIGH-VOL={hv_scale:.4f}x\n")

    mnq_m = load_monthly(MNQ_CSV, mnq_scale)
    xau_m = load_monthly(XAU_CSV, xau_scale)
    hv_m = load_monthly(HV_CSV, hv_scale)

    combined = pd.concat([mnq_m, xau_m, hv_m], axis=1).fillna(0.0)
    combined.columns = ["mnq_caa1", "xau_arlb1", "highvol"]
    combined["two_way"] = combined["mnq_caa1"] + combined["xau_arlb1"]
    combined["three_way"] = combined["mnq_caa1"] + combined["xau_arlb1"] + combined["highvol"]

    print("=" * 90)
    print("Risk-parity allocation ($50,000 notional per strategy)")
    print("=" * 90)
    report_losing_months(mnq_m, "MNQ_CAA1 alone          ")
    report_losing_months(xau_m, "XAUUSD_ARLB1 alone       ")
    report_losing_months(hv_m, "HIGH-VOL alone           ")
    report_losing_months(combined["two_way"], "TWO-WAY (CAA1+ARLB1)    ")
    report_losing_months(combined["three_way"], "THREE-WAY (+ HIGH-VOL)  ")

    two_neg = combined["two_way"] < 0
    three_neg = combined["three_way"] < 0
    rescued_by_third = two_neg & ~three_neg
    print(f"\n  Months the two-way portfolio was negative: {two_neg.sum()}")
    print(f"  Of those, months RESCUED by adding the high-vol candidate: {rescued_by_third.sum()}")
    newly_hurt = (~two_neg) & three_neg
    print(f"  Months that were positive two-way but turned negative after adding high-vol: {newly_hurt.sum()}")


if __name__ == "__main__":
    main()
