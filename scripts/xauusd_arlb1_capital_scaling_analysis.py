"""XAUUSD_ARLB1 -- capital-scaling analysis, owner-directed finalization
(2026-09-06): "capital if it can be scaled to gain more, be dynamic in
all angles." XAUUSD_ARLB1's own registered hypothesis and Stage 2
execution design (60-minute time exit + 21.63pt catastrophic stop) are
entirely UNMODIFIED -- this is a pure position-sizing/capital-allocation
analysis on the already-simulated trade log (`xauusd_arlb1_trade_log_
2020_2025.csv`, from `xauusd_arlb1_daily_weekly_monthly_pnl.py`).

Because position size (lots) and dollar risk both scale identically
with capital under the adopted 1%-risk-per-trade convention (the stop
distance is FIXED in price units, so dollar risk per trade = lots x
STOP_POINTS x POINT_VALUE_USD_PER_LOT, and lots = 0.01 x capital /
(STOP_POINTS x POINT_VALUE_USD_PER_LOT)), the entire P&L series scales
LINEARLY with capital -- annualized ROI% is therefore capital-invariant
BY CONSTRUCTION under this convention, not a new empirical finding.
What this script actually adds: (1) a concrete lot-size/dollar table
across several realistic capital tiers so the scaling is not left
abstract, and (2) an explicit, disclosed discussion of where this
linear-scaling ASSUMPTION could break down (market impact/slippage
at large size) -- an engineering judgment, not a tested claim, since
this program has no data on fills beyond the size implied by ordinary
retail/small-fund trading.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

TRADES_CSV = Path(__file__).resolve().parent.parent / "reports" / "xauusd_arlb1_trade_log_2020_2025.csv"
STOP_POINTS = 21.63
POINT_VALUE_PER_MINI_LOT = 10.0  # $/point, 1 mini lot = 10oz
RISK_FRACTION = 0.01
YEARS = 6.0

# Capital tiers to illustrate, expressed as a multiple of the 1-mini-lot baseline capital.
LOT_MULTIPLES = [1, 2, 5, 10, 25, 50, 100]


def max_drawdown(cum: np.ndarray) -> float:
    running_max = np.maximum.accumulate(cum)
    dd = cum - running_max
    return dd.min()


def main():
    trades = pd.read_csv(TRADES_CSV, parse_dates=["entry_ts"]).sort_values("entry_ts")
    base_pnl = trades["net_pnl_usd"].to_numpy()  # 1 mini lot
    base_total = base_pnl.sum()
    base_dd = max_drawdown(np.cumsum(base_pnl))

    # Use the EMPIRICAL worst single-trade loss (net of spread) as the sizing basis, not the
    # pure stop distance alone -- matches the already-published v22.97 figure (-22.427pt) and
    # is the true worst case actually realized in the 2020-2025 simulation.
    empirical_worst_loss_pts = -trades["net_pnl_pts"].min()
    catastrophic_loss_1_lot = empirical_worst_loss_pts * POINT_VALUE_PER_MINI_LOT
    base_capital = catastrophic_loss_1_lot / RISK_FRACTION

    print(f"Baseline (1 mini lot / 10oz): catastrophic max loss/trade = ${catastrophic_loss_1_lot:,.2f}")
    print(f"Implied account at {RISK_FRACTION:.0%} risk-per-trade convention: ${base_capital:,.2f}")
    print(f"Baseline total net P&L (2020-2025, 6yr): ${base_total:,.2f}")
    print(f"Baseline max drawdown (trade-by-trade cumulative curve): ${base_dd:,.2f}")
    print(f"Baseline annualized ROI: {100 * (base_total / YEARS) / base_capital:.2f}%/year\n")

    print(f"{'Lots (mini)':>12} {'Std-lot equiv':>14} {'Implied capital':>16} {'6yr net P&L':>14} "
          f"{'Ann. P&L':>12} {'Ann. ROI%':>10} {'Max DD':>12} {'DD % of capital':>16}")
    for mult in LOT_MULTIPLES:
        capital = base_capital * mult
        total_pnl = base_total * mult
        ann_pnl = total_pnl / YEARS
        dd = base_dd * mult
        roi = 100 * ann_pnl / capital
        dd_pct = 100 * dd / capital
        std_lot_equiv = mult / 10.0  # 10 mini lots = 1 standard 100oz lot
        print(f"{mult:>12} {std_lot_equiv:>14.2f} {capital:>16,.0f} {total_pnl:>14,.2f} "
              f"{ann_pnl:>12,.2f} {roi:>10.2f} {dd:>12,.2f} {dd_pct:>16.2f}")

    print(f"\n{'=' * 90}\nInterpretation")
    print("=" * 90)
    print("ROI% is IDENTICAL across every row by construction -- lots scale linearly with capital under")
    print("the fixed 1%-risk/fixed-stop-distance convention, so the dollar P&L and dollar drawdown scale")
    print("linearly too. This is a mechanical consequence of the sizing rule, not a new empirical result.")
    print("What genuinely matters for 'can this scale' is whether fills/spread stay realistic at larger")
    print("size -- spot XAU/USD is one of the deepest, most liquid OTC markets in the world, and this")
    print("candidate trades ~1.25x/day (max 2/day), so at any realistically deployable scale for an")
    print("individual or small fund (up to at least the 100-mini-lot / 10-standard-lot row above, i.e.")
    print("$2.2M+ implied capital), meaningful market impact is not expected -- an engineering judgment,")
    print("not a tested claim, since no fill data beyond the corpus's own quoted spread exists in this")
    print("research environment.")


if __name__ == "__main__":
    main()
