"""Portfolio-level diversification analysis: does COMBINING the two
already-validated, independent star candidates (MNQ_CAA1 and
XAUUSD_ARLB1 -- different instruments, different mechanisms, different
sessions/timezones) into a single simple portfolio reduce the number of
losing months relative to either standalone -- directly motivated by
the owner's own explicit new deployment bar (2026-09-06): "we can allow
to lose days but at the end on the month make profits."

Neither candidate's own registered hypothesis, Stage 1/2 record, or
research classification is modified by this analysis -- this is a pure
portfolio-construction exercise on the two ALREADY-SIMULATED trade logs
(`mnq_caa1_trade_log_2020_2025.csv`, `xauusd_arlb1_trade_log_2020_2025.csv`),
identical in spirit to standard portfolio-diversification theory: two
genuinely uncorrelated return streams should smooth out each other's
own losing periods more often than not, even if neither alone clears a
"no losing months" bar.

Capital allocation convention, disclosed explicitly (engineering
judgment, not evidence): $50,000 allocated to EACH strategy (an
arbitrary common capital unit chosen only to make the two P&L series
comparable), scaled from each strategy's own already-published implied-
capital-per-unit figure (MNQ_CAA1: $55,200/contract; XAUUSD_ARLB1:
$22,427/mini lot) -- i.e. a risk-parity-style equal-capital split, not
an equal-lots-naive sum. A naive equal-units (1 contract + 1 mini lot)
comparison is also reported for a robustness cross-check.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

MNQ_CSV = Path(__file__).resolve().parent.parent / "reports" / "mnq_caa1_trade_log_2020_2025.csv"
XAU_CSV = Path(__file__).resolve().parent.parent / "reports" / "xauusd_arlb1_trade_log_2020_2025.csv"

MNQ_IMPLIED_CAPITAL_PER_UNIT = 55200.0  # $/contract, v22.33
XAU_IMPLIED_CAPITAL_PER_UNIT = 22427.0  # $/mini lot, this finalization's own refined figure
ALLOCATION_PER_STRATEGY = 50000.0


def load_monthly(csv_path: Path, scale: float) -> pd.Series:
    df = pd.read_csv(csv_path)
    df["net_pnl_usd_scaled"] = df["net_pnl_usd"] * scale
    monthly = df.groupby("month")["net_pnl_usd_scaled"].sum()
    return monthly


def report_losing_months(monthly: pd.Series, label: str):
    n = len(monthly)
    losing = (monthly < 0).sum()
    winning = (monthly > 0).sum()
    print(f"  {label}: {n} active months, {winning} winning ({100*winning/n:.1f}%), "
          f"{losing} losing ({100*losing/n:.1f}%), total=${monthly.sum():,.2f}, "
          f"worst month=${monthly.min():,.2f}, best month=${monthly.max():,.2f}")


def main():
    print("=" * 90)
    print("PART 1: risk-parity allocation ($50,000 notional to each strategy)")
    print("=" * 90)
    mnq_scale_rp = ALLOCATION_PER_STRATEGY / MNQ_IMPLIED_CAPITAL_PER_UNIT
    xau_scale_rp = ALLOCATION_PER_STRATEGY / XAU_IMPLIED_CAPITAL_PER_UNIT
    print(f"  MNQ_CAA1 scale factor: {mnq_scale_rp:.4f}x (contracts-equivalent)")
    print(f"  XAUUSD_ARLB1 scale factor: {xau_scale_rp:.4f}x (mini-lots-equivalent)\n")

    mnq_monthly_rp = load_monthly(MNQ_CSV, mnq_scale_rp)
    xau_monthly_rp = load_monthly(XAU_CSV, xau_scale_rp)
    combined_rp = pd.concat([mnq_monthly_rp, xau_monthly_rp], axis=1).fillna(0.0)
    combined_rp.columns = ["mnq", "xau"]
    combined_rp["total"] = combined_rp["mnq"] + combined_rp["xau"]

    report_losing_months(mnq_monthly_rp, "MNQ_CAA1 standalone   ")
    report_losing_months(xau_monthly_rp, "XAUUSD_ARLB1 standalone")
    report_losing_months(combined_rp["total"], "COMBINED PORTFOLIO    ")

    # Months where one strategy is negative -- how often does the other offset it?
    mnq_neg = combined_rp["mnq"] < 0
    xau_neg = combined_rp["xau"] < 0
    both_neg = mnq_neg & xau_neg
    either_neg = mnq_neg | xau_neg
    rescued = either_neg & ~ (combined_rp["total"] < 0)
    print(f"\n  Months where MNQ_CAA1 alone was negative: {mnq_neg.sum()}")
    print(f"  Months where XAUUSD_ARLB1 alone was negative: {xau_neg.sum()}")
    print(f"  Months where BOTH were negative simultaneously: {both_neg.sum()}")
    print(f"  Months where at least one was negative: {either_neg.sum()}")
    print(f"  Of those, months 'rescued' by the other (combined total still positive): {rescued.sum()} "
          f"({100*rescued.sum()/either_neg.sum():.1f}% of at-risk months)")

    print(f"\n{'=' * 90}\nPART 2: naive equal-units sanity check (1 MNQ contract + 1 XAU mini lot)")
    print("=" * 90)
    mnq_monthly_naive = load_monthly(MNQ_CSV, 1.0)
    xau_monthly_naive = load_monthly(XAU_CSV, 1.0)
    combined_naive = pd.concat([mnq_monthly_naive, xau_monthly_naive], axis=1).fillna(0.0)
    combined_naive.columns = ["mnq", "xau"]
    combined_naive["total"] = combined_naive["mnq"] + combined_naive["xau"]
    report_losing_months(mnq_monthly_naive, "MNQ_CAA1 standalone   ")
    report_losing_months(xau_monthly_naive, "XAUUSD_ARLB1 standalone")
    report_losing_months(combined_naive["total"], "COMBINED PORTFOLIO    ")


if __name__ == "__main__":
    main()
