"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.238+)

Owner-directed (2026-09-09, chosen via AskUserQuestion): "Revisit capital
-sizing convention" -- a Stage 3 CAPITAL-ALLOCATION decision (Part II
Sec II.9), not a re-test or modification of either registered mechanism.
MNQ_CAA1 and XAUUSD_ARLB1 remain entirely FROZEN throughout -- no entry,
exit, threshold, stop, or filter is touched. This only asks: given the
SAME historical trades under the SAME already-registered, already
-causally-verified execution design (the current recommended filtered
version -- LOW-overnight-range for MNQ_CAA1, NARROW-Asian-range for
XAUUSD_ARLB1, per v22.225/227-229), what is a still-disciplined
alternative to the project's own primary 1%-risk-vs-worst-observed-trade
sizing basis, and what tradeoff does each alternative actually make?

The primary convention (worst historical REALIZED loss as the 1%-risk
basis) is maximally conservative by construction -- no historical trade
can ever consume more than 1% of equity. Track A (v22.233) already
showed sizing against the 95th-percentile MAE instead of the single
worst trade roughly DOUBLES both candidates' own reported annualized ROI
-- but that comparison used MAE (max adverse excursion, computed on the
BASE/unfiltered event population) rather than REALIZED trade outcomes
under the actual current recommended (filtered) execution design, and
did not disclose how often, or by how much, each alternative basis would
actually have been exceeded historically. This script closes that gap
honestly: it uses the FILTERED trade logs' own REALIZED net P&L (the
actual dollar outcome under the current recommended stop/exit design,
catastrophic stop already included) as the loss distribution, computes
several disciplined sizing bases from it, and for each reports (a) the
implied 1%-risk account size, (b) the resulting annualized ROI, and (c)
CRITICALLY -- how many historical trades exceeded that basis and what
fraction of account equity the single worst historical trade would
actually have consumed under that sizing choice. No basis is presented
without its own exceedance disclosure.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

CAA1_PATH = "reports/mnq_caa1_filtered_trade_log_2020_2025.csv"
ARLB1_PATH = "reports/xauusd_arlb1_filtered_trade_log_2020_2026.csv"

# The already-established, causally-verified catastrophic-stop dollar distances
# (fixed by construction, unchanged, per v22.33 [MNQ_CAA1] and v22.97/101 [XAUUSD_ARLB1]).
CAA1_CATASTROPHIC_STOP_USD = 552.08   # 276.04pt x $2/point, 3x dev-p95 MAE
ARLB1_CATASTROPHIC_STOP_USD = 220.10  # 22.01pt (incl. real spread) x $10/point, mini lot, 3x dev-p95 MAE

RISK_PCT = 0.01


def analyze(name: str, path: str, catastrophic_stop_usd: float):
    df = pd.read_csv(path, parse_dates=["entry_ts"])
    losses = -df.loc[df["net_pnl_usd"] < 0, "net_pnl_usd"]  # positive-valued loss magnitudes
    total_pnl = df["net_pnl_usd"].sum()
    span_years = (df["entry_ts"].max() - df["entry_ts"].min()).days / 365.25
    n = len(df)

    print(f"\n{'=' * 100}\n{name}  (n={n}, span={span_years:.2f}yr, total net P&L=${total_pnl:,.2f}, "
          f"{df['stopped_out'].sum()} stopped-out trades)")
    print("=" * 100)

    bases = {
        "Worst observed loss (PRIMARY convention)": losses.max(),
        "99th-percentile loss": np.percentile(losses, 99),
        "95th-percentile loss": np.percentile(losses, 95),
        "90th-percentile loss": np.percentile(losses, 90),
        "Catastrophic-stop distance (fixed, by construction)": catastrophic_stop_usd,
    }

    worst_loss = losses.max()

    print(f"{'Basis':<52}{'Basis $':>10}{'Account $':>12}{'ROI/yr':>9}{'#Exceed':>9}{'WorstTrade%OfAcct':>18}")
    for label, basis in bases.items():
        account = basis / RISK_PCT
        roi = (total_pnl / span_years) / account * 100
        n_exceed = int((losses > basis).sum())
        worst_pct_of_acct = worst_loss / account * 100
        print(f"{label:<52}{basis:>10,.2f}{account:>12,.0f}{roi:>8.2f}%{n_exceed:>9}{worst_pct_of_acct:>17.2f}%")

    print(f"\n  Loss distribution: mean=${losses.mean():,.2f}  median=${losses.median():,.2f}  "
          f"n_losing_trades={len(losses)}  max=${losses.max():,.2f}")


def main():
    analyze("MNQ_CAA1 (current recommended: LOW-overnight-range filtered)", CAA1_PATH, CAA1_CATASTROPHIC_STOP_USD)
    analyze("XAUUSD_ARLB1 (current recommended: NARROW-Asian-range filtered)", ARLB1_PATH, ARLB1_CATASTROPHIC_STOP_USD)

    print(f"\n{'=' * 100}\nInterpretation (Stage 3 capital-allocation only -- no mechanism, entry, exit, stop, or")
    print("threshold of either registered candidate is touched by this analysis)")
    print("=" * 100)
    print("Every basis less conservative than 'worst observed loss' means the account WOULD, at least")
    print("once in the historical record, have taken a single-trade loss larger than the planned 1% --")
    print("the '#Exceed' and 'WorstTrade%OfAcct' columns state exactly how often and how much.")


if __name__ == "__main__":
    main()
