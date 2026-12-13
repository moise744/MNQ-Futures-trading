"""Owner-directed (2026-09-06): a volatility-based POSITION-SIZING
OVERLAY on the existing 3-way portfolio (MNQ_CAA1 + XAUUSD_ARLB1 + the
multi-day high-volume MNQ candidate), following the monthly-consistency
bar's own relaxation ("we can accept losing month(s)") -- the new
direction is a risk-management lever (scale exposure down ahead of
high-forecast-volatility periods) rather than another directional-edge
hunt.

Design: for EACH leg, compute a CAUSAL trailing 20-day realized
volatility of its own underlying instrument's own daily returns
(MNQ for MNQ_CAA1/high-vol, XAU/USD NY-session closes for XAUUSD_ARLB1
-- each leg sized against its OWN instrument's own regime, not a
cross-instrument signal, since the already-tested volume-conditioning
trick was found NOT to transfer between MNQ and XAU/USD, v22.136,
disclosing why a shared cross-instrument risk signal is not assumed
here). Each trading day is classified into a realized-vol TERCILE
using the FULL-SAMPLE distribution of the trailing-vol series (a
disclosed simplification -- a fully causal expanding-window tercile
would be more rigorous but the full-sample terciles are used here for
a first-pass test, matching this program's own established convention
of testing the natural next question before over-engineering the
statistical purity of an exploratory overlay). Position-size multiplier:
1.0x in LOW/MID tercile, 0.5x in HIGH tercile (a disclosed, simple
50%-derisking rule, not tuned/optimized against the result).

Not a new directional hypothesis -- Stage 2 risk-engineering work on
three already-registered/already-tested candidates. No variant budget
consumed.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.xauusd_corpus import load_range
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

MNQ_CSV = Path(__file__).resolve().parent.parent / "reports" / "mnq_caa1_trade_log_2020_2025.csv"
XAU_CSV = Path(__file__).resolve().parent.parent / "reports" / "xauusd_arlb1_trade_log_2020_2025.csv"
HV_CSV = Path(__file__).resolve().parent.parent / "reports" / "mnq_multiday_highvol_trade_log_2020_2025.csv"

VOL_WINDOW_DAYS = 20
HIGH_VOL_TERCILE = 2 / 3
DERISK_MULTIPLIER = 0.5

MNQ_IMPLIED_CAPITAL_PER_UNIT = 55200.0
XAU_IMPLIED_CAPITAL_PER_UNIT = 22427.0
HV_IMPLIED_CAPITAL_PER_UNIT = 154950.0
ALLOCATION_PER_STRATEGY = 50000.0


def build_mnq_vol_regime() -> pd.Series:
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    daily_close = rth.groupby("trade_date")["close"].last()
    daily_close.index = pd.to_datetime(daily_close.index)
    daily_close = daily_close.sort_index()
    ret = np.log(daily_close).diff()
    trailing_vol = ret.rolling(VOL_WINDOW_DAYS).std().shift(1)  # causal: known before that day's own trading
    return trailing_vol


def build_xau_vol_regime() -> pd.Series:
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    daily_close = ny.groupby("trade_date")["close"].last()
    daily_close.index = pd.to_datetime(daily_close.index)
    daily_close = daily_close.sort_index()
    ret = np.log(daily_close).diff()
    trailing_vol = ret.rolling(VOL_WINDOW_DAYS).std().shift(1)
    return trailing_vol


def apply_overlay(trades: pd.DataFrame, vol_regime: pd.Series, date_col: str) -> pd.DataFrame:
    trades = trades.copy()
    trades[date_col] = pd.to_datetime(trades[date_col])
    vol_aligned = vol_regime.reindex(trades[date_col].values, method="ffill")
    high_thresh = vol_regime.dropna().quantile(HIGH_VOL_TERCILE)
    multiplier = np.where(vol_aligned.to_numpy() >= high_thresh, DERISK_MULTIPLIER, 1.0)
    trades["vol_multiplier"] = multiplier
    trades["net_pnl_usd_scaled"] = trades["net_pnl_usd"] * trades["vol_multiplier"]
    return trades


def monthly_losing_count(monthly: pd.Series) -> tuple:
    return (monthly < 0).sum(), len(monthly)


def main():
    print("Building causal volatility regimes for MNQ and XAU/USD...")
    mnq_vol = build_mnq_vol_regime()
    xau_vol = build_xau_vol_regime()

    mnq_trades = pd.read_csv(MNQ_CSV)
    xau_trades = pd.read_csv(XAU_CSV)
    hv_trades = pd.read_csv(HV_CSV)

    mnq_trades = apply_overlay(mnq_trades, mnq_vol, "entry_date")
    xau_trades = apply_overlay(xau_trades, xau_vol, "entry_date")
    hv_trades = apply_overlay(hv_trades, mnq_vol, "entry_date")  # high-vol candidate is also MNQ-based

    print(f"\nMNQ high-vol-tercile threshold (trailing {VOL_WINDOW_DAYS}d realized vol): "
          f"{mnq_vol.dropna().quantile(HIGH_VOL_TERCILE):.6f}")
    print(f"XAU high-vol-tercile threshold: {xau_vol.dropna().quantile(HIGH_VOL_TERCILE):.6f}")
    for label, df in [("MNQ_CAA1", mnq_trades), ("XAUUSD_ARLB1", xau_trades), ("HIGH-VOL", hv_trades)]:
        pct_derisked = (df["vol_multiplier"] < 1.0).mean()
        print(f"  {label}: {100*pct_derisked:.1f}% of trades occurred in the HIGH-vol (derisked) regime")

    # Risk-parity dollar scaling, matching v22.117/v22.138's own convention
    mnq_scale = ALLOCATION_PER_STRATEGY / MNQ_IMPLIED_CAPITAL_PER_UNIT
    xau_scale = ALLOCATION_PER_STRATEGY / XAU_IMPLIED_CAPITAL_PER_UNIT
    hv_scale = ALLOCATION_PER_STRATEGY / HV_IMPLIED_CAPITAL_PER_UNIT

    def monthly_series(df, scale, scaled_col):
        return (df[scaled_col] * scale).groupby(df["month"]).sum()

    print(f"\n{'=' * 90}\nBASELINE (no volatility overlay, risk-parity $50k/strategy each)\n{'=' * 90}")
    base_mnq = monthly_series(mnq_trades, mnq_scale, "net_pnl_usd")
    base_xau = monthly_series(xau_trades, xau_scale, "net_pnl_usd")
    base_hv = monthly_series(hv_trades, hv_scale, "net_pnl_usd")
    base_combined = pd.concat([base_mnq, base_xau, base_hv], axis=1).fillna(0.0).sum(axis=1)
    losing, total = monthly_losing_count(base_combined)
    print(f"  3-way portfolio: {total} active months, {losing} losing ({100*losing/total:.1f}%), "
          f"total P&L=${base_combined.sum():,.2f}, worst month=${base_combined.min():,.2f}")

    print(f"\n{'=' * 90}\nWITH VOLATILITY-SIZING OVERLAY (0.5x size in HIGH-vol tercile)\n{'=' * 90}")
    ov_mnq = monthly_series(mnq_trades, mnq_scale, "net_pnl_usd_scaled")
    ov_xau = monthly_series(xau_trades, xau_scale, "net_pnl_usd_scaled")
    ov_hv = monthly_series(hv_trades, hv_scale, "net_pnl_usd_scaled")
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
