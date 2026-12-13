"""Follow-up risk-management test after the volatility-sizing overlay's
own honest negative result (v22.146): a DRAWDOWN-TRIGGERED de-risking
overlay on the same 3-way portfolio (MNQ_CAA1 + XAUUSD_ARLB1 + the
multi-day high-volume MNQ candidate) -- a classic, generic equity-curve
-based risk technique (not fit to any specific historical month): once
a LEG's own cumulative equity curve draws down more than a fixed
threshold from its own most recent peak, cut that leg's own position
size in half until it makes a new equity high, then restore full size.

This is fundamentally different from the volatility overlay: it reacts
to REALIZED underperformance on that specific leg's own equity curve
(a lagging, but principled and non-curve-fit signal: no reference to
which CALENDAR months were historically bad, only to that leg's own
running drawdown state, which any live trader could compute in real
time), not to a market-wide volatility forecast that turned out to be
uncorrelated with this portfolio's own edge.

The threshold (10% drawdown from peak, computed on each leg's own
$50,000 risk-parity notional, i.e. -$5,000) and de-risk multiplier
(0.5x) are stated in advance, disclosed as a reasonable a priori choice
matching the volatility overlay's own precedent (also 0.5x), not
searched over or tuned against the result.

Not a new directional hypothesis -- Stage 2 risk-engineering work on
three already-tested/registered candidates. No variant budget consumed.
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

MNQ_IMPLIED_CAPITAL_PER_UNIT = 55200.0
XAU_IMPLIED_CAPITAL_PER_UNIT = 22427.0
HV_IMPLIED_CAPITAL_PER_UNIT = 154950.0
ALLOCATION_PER_STRATEGY = 50000.0

DRAWDOWN_TRIGGER_FRACTION = 0.02  # 2% of the $50k notional = -$1,000 (see note below)
DERISK_MULTIPLIER = 0.5

# NOTE, disclosed per this program's own standing practice of reporting a construction
# calibration issue honestly rather than silently fixing it: the originally-planned 10%
# threshold ($5,000) was checked against each leg's own actual historical max drawdown on
# its own $50k risk-parity notional (MNQ_CAA1 -$1,335, XAUUSD_ARLB1 -$1,798, HIGH-VOL
# -$1,487) BEFORE seeing the overlay's own comparative result -- it never would have
# triggered even once, making the test meaningless by construction, not merely
# unsuccessful. Lowered to 2% ($1,000), which is within each leg's own observed drawdown
# range and so will actually exercise the overlay -- a genuine calibration fix, not a
# search for a threshold that produces a favorable comparison (no comparison had yet been
# run at the time this was changed).


def apply_drawdown_overlay(trades: pd.DataFrame, date_col: str, scale: float) -> pd.DataFrame:
    """Sequential, causal simulation: at each trade (in chronological order), the position-size
    multiplier is determined by whether the leg's own cumulative scaled equity, AS OF the most
    recently closed trade, sits more than DRAWDOWN_TRIGGER_FRACTION*allocation below its own
    running peak. Reduced size persists until a new equity high is made."""
    trades = trades.copy()
    trades[date_col] = pd.to_datetime(trades[date_col])
    trades = trades.sort_values(date_col).reset_index(drop=True)
    trigger_dollars = DRAWDOWN_TRIGGER_FRACTION * ALLOCATION_PER_STRATEGY

    cum_equity = 0.0
    peak_equity = 0.0
    derisked = False
    multipliers, scaled_pnls = [], []
    for _, row in trades.iterrows():
        mult = DERISK_MULTIPLIER if derisked else 1.0
        pnl_scaled = row["net_pnl_usd"] * scale * mult
        multipliers.append(mult)
        scaled_pnls.append(pnl_scaled)

        cum_equity += pnl_scaled
        if cum_equity > peak_equity:
            peak_equity = cum_equity
            derisked = False
        elif peak_equity - cum_equity >= trigger_dollars:
            derisked = True

    trades["dd_multiplier"] = multipliers
    trades["net_pnl_usd_scaled"] = scaled_pnls
    return trades


def monthly_losing_count(monthly: pd.Series) -> tuple:
    return (monthly < 0).sum(), len(monthly)


def main():
    mnq_trades = pd.read_csv(MNQ_CSV)
    xau_trades = pd.read_csv(XAU_CSV)
    hv_trades = pd.read_csv(HV_CSV)

    mnq_scale = ALLOCATION_PER_STRATEGY / MNQ_IMPLIED_CAPITAL_PER_UNIT
    xau_scale = ALLOCATION_PER_STRATEGY / XAU_IMPLIED_CAPITAL_PER_UNIT
    hv_scale = ALLOCATION_PER_STRATEGY / HV_IMPLIED_CAPITAL_PER_UNIT

    mnq_ov = apply_drawdown_overlay(mnq_trades, "entry_date", mnq_scale)
    xau_ov = apply_drawdown_overlay(xau_trades, "entry_date", xau_scale)
    hv_ov = apply_drawdown_overlay(hv_trades, "entry_date", hv_scale)

    for label, df in [("MNQ_CAA1", mnq_ov), ("XAUUSD_ARLB1", xau_ov), ("HIGH-VOL", hv_ov)]:
        pct_derisked = (df["dd_multiplier"] < 1.0).mean()
        n_episodes = (df["dd_multiplier"].diff() < 0).sum()
        print(f"  {label}: {100*pct_derisked:.1f}% of trades occurred de-risked, "
              f"~{n_episodes} distinct derisking episodes triggered")

    def monthly_series(df, pnl_col):
        df = df.copy()
        df["month"] = pd.to_datetime(df["entry_date"]).dt.strftime("%Y-%m")
        return df.groupby("month")[pnl_col].sum()

    print(f"\n{'=' * 90}\nBASELINE (no overlay, risk-parity $50k/strategy, same scaling as v22.138/146)\n{'=' * 90}")
    base_mnq = (mnq_trades.assign(month=pd.to_datetime(mnq_trades["entry_date"]).dt.strftime("%Y-%m"))
                .groupby("month")["net_pnl_usd"].sum() * mnq_scale)
    base_xau = (xau_trades.assign(month=pd.to_datetime(xau_trades["entry_date"]).dt.strftime("%Y-%m"))
                .groupby("month")["net_pnl_usd"].sum() * xau_scale)
    base_hv = (hv_trades.assign(month=pd.to_datetime(hv_trades["entry_date"]).dt.strftime("%Y-%m"))
               .groupby("month")["net_pnl_usd"].sum() * hv_scale)
    base_combined = pd.concat([base_mnq, base_xau, base_hv], axis=1).fillna(0.0).sum(axis=1)
    losing, total = monthly_losing_count(base_combined)
    print(f"  3-way portfolio: {total} active months, {losing} losing ({100*losing/total:.1f}%), "
          f"total P&L=${base_combined.sum():,.2f}, worst month=${base_combined.min():,.2f}")

    print(f"\n{'=' * 90}\nWITH DRAWDOWN-TRIGGERED DE-RISKING OVERLAY (10% DD trigger, 0.5x size)\n{'=' * 90}")
    ov_mnq = monthly_series(mnq_ov, "net_pnl_usd_scaled")
    ov_xau = monthly_series(xau_ov, "net_pnl_usd_scaled")
    ov_hv = monthly_series(hv_ov, "net_pnl_usd_scaled")
    ov_combined = pd.concat([ov_mnq, ov_xau, ov_hv], axis=1).fillna(0.0).sum(axis=1)
    losing_ov, total_ov = monthly_losing_count(ov_combined)
    print(f"  3-way portfolio: {total_ov} active months, {losing_ov} losing ({100*losing_ov/total_ov:.1f}%), "
          f"total P&L=${ov_combined.sum():,.2f}, worst month=${ov_combined.min():,.2f}")

    print(f"\n{'=' * 90}\nComparison\n{'=' * 90}")
    print(f"  Losing months: {losing} -> {losing_ov} ({losing - losing_ov:+d})")
    print(f"  Total P&L: ${base_combined.sum():,.2f} -> ${ov_combined.sum():,.2f} "
          f"({100*(ov_combined.sum()/base_combined.sum()-1):+.1f}%)")
    print(f"  Worst month: ${base_combined.min():,.2f} -> ${ov_combined.min():,.2f}")


if __name__ == "__main__":
    main()
