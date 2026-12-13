"""XAU/USD Phase 9 -- H47 strategy assembly: frozen design (entry, hold,
stop) assembled together for the standing RESEARCH_RULES.md 0.23 disclosure
requirements (monthly P&L consistency, day-trading feasibility) and a
Stage 2 (0.14) capital/position-sizing estimate. Reuses the exact,
already-validated construction from H47 (entry) and the holding-period/
stop-loss execution-layer results (1-day hold, 2.0x realized-vol stop) --
no new statistical claim, a Stage 2 assembly/disclosure exercise.
Not logged against the variant budget (matches every other Stage 2
execution-structure script this session).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import sharpe_ratio
from engine.xauusd_corpus import load_range, resample

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2022-12-31"
DGS10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dgs10.csv"
DFII10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dfii10.csv"
FIXED_THRESHOLD = 0.0300
VOL_WINDOW = 20
STOP_MULTIPLE = 2.0
RISK_PER_TRADE_PCT = 0.02  # Stage 2 illustrative sizing input, per RESEARCH_RULES.md 0.1's "stated risk-per-trade pct"


def load_fred(path: Path, col: str) -> pd.Series:
    d = pd.read_csv(path, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")[col], errors="coerce").ffill().dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print(f"Loading gold {SAMPLE_START} -> {SAMPLE_END}...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    gold_daily = resample(gold_df, "D")[["timestamp", "open", "high", "low", "close"]].reset_index(drop=True)

    dgs10 = load_fred(DGS10_PATH, "DGS10").resample("D").last().dropna()
    dfii10 = load_fred(DFII10_PATH, "DFII10").resample("D").last().dropna()
    breakeven = (dgs10 - dfii10).dropna().rename("breakeven")

    gold_daily["date"] = gold_daily["timestamp"].dt.normalize()
    gold_daily["_full_series_return"] = gold_daily["close"].diff()
    gold_daily["realized_vol"] = gold_daily["_full_series_return"].rolling(VOL_WINDOW).std().shift(1)

    be_df = breakeven.to_frame()
    be_df["date"] = be_df.index.normalize()
    merged = pd.merge(gold_daily, be_df[["date", "breakeven"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["breakeven_change"] = merged["breakeven"].diff()
    merged["prior_close"] = merged["close"].shift(1)
    merged["gold_return"] = merged["close"] - merged["prior_close"]

    valid = merged.dropna(subset=["breakeven_change", "gold_return", "realized_vol", "prior_close"]).reset_index(drop=True)
    valid = valid[valid["realized_vol"] > 0].reset_index(drop=True)
    subset = valid[valid["breakeven_change"].abs() >= FIXED_THRESHOLD].sort_values("date").reset_index(drop=True)
    print(f"Frozen design: threshold>={FIXED_THRESHOLD}, 1-day hold, {STOP_MULTIPLE}x realized-vol stop")
    print(f"Qualifying trade days: n={len(subset)}")

    trade_side = np.sign(subset["breakeven_change"])
    stop_dist = STOP_MULTIPLE * subset["realized_vol"]
    is_long = trade_side > 0
    is_short = trade_side < 0
    long_stop_level = subset["prior_close"] - stop_dist
    short_stop_level = subset["prior_close"] + stop_dist
    long_stopped = is_long & (subset["low"] <= long_stop_level)
    short_stopped = is_short & (subset["high"] >= short_stop_level)

    exit_price = subset["close"].copy()
    exit_price[long_stopped] = long_stop_level[long_stopped]
    exit_price[short_stopped] = short_stop_level[short_stopped]
    subset["trade_return"] = trade_side * (exit_price - subset["prior_close"])
    subset["stop_dist"] = stop_dist

    print("\n" + "=" * 70)
    print("AGGREGATE STATS")
    print("=" * 70)
    total = subset["trade_return"].sum()
    mean = subset["trade_return"].mean()
    win_rate = (subset["trade_return"] > 0).mean()
    sr = sharpe_ratio(subset["trade_return"].tolist())
    print(f"  n trades: {len(subset)}")
    print(f"  Total return: {total:+.2f} pts")
    print(f"  Mean per trade: {mean:+.4f} pts")
    print(f"  Win rate: {win_rate*100:.1f}%")
    print(f"  Sharpe (per-trade): {sr:+.4f}")

    print("\n" + "=" * 70)
    print("RESEARCH_RULES.md 0.23 -- DAY-TRADING (SAME-DAY CLOSEOUT) FEASIBILITY")
    print("=" * 70)
    print("  Entry: prior day's close. Exit: signal day's close (or intraday stop).")
    print("  This mechanism's own construction crosses one full overnight session boundary")
    print("  (entry executed at close, held through the following session, exited at the NEXT")
    print("  close) -- it is NOT same-day closeable as currently constructed. Disclosed per")
    print("  RESEARCH_RULES.md 0.23: for the XAU/USD track this is a disclosure requirement only, not a")
    print("  gate (0.23's hard intraday-only requirement is explicitly scoped to the MNQ track).")

    print("\n" + "=" * 70)
    print("RESEARCH_RULES.md 0.23 -- MONTHLY P&L CONSISTENCY")
    print("=" * 70)
    subset["month"] = subset["date"].dt.to_period("M")
    monthly = subset.groupby("month")["trade_return"].sum()
    n_months = len(monthly)
    pct_profitable = (monthly > 0).mean() * 100
    print(f"  Months with >=1 trade: {n_months}")
    print(f"  Profitable months: {pct_profitable:.1f}%")
    print(f"  Best month: {monthly.max():+.2f} pts ({monthly.idxmax()})")
    print(f"  Worst month: {monthly.min():+.2f} pts ({monthly.idxmin()})")
    print(f"  Mean monthly P&L: {monthly.mean():+.2f} pts")
    print(f"  Max monthly drawdown (single worst month): {monthly.min():+.2f} pts")
    # running cumulative drawdown across months (peak-to-trough)
    cum = monthly.cumsum()
    running_max = cum.cummax()
    drawdown = cum - running_max
    print(f"  Max cumulative (peak-to-trough) monthly drawdown: {drawdown.min():+.2f} pts")

    print("\n" + "=" * 70)
    print("STAGE 2 -- CAPITAL / POSITION-SIZING ESTIMATE (RESEARCH_RULES.md 0.1/0.14)")
    print("=" * 70)
    print(f"  Stop distance (this design's own, not chosen to fit a budget): "
          f"mean={subset['stop_dist'].mean():.2f} pts, median={subset['stop_dist'].median():.2f} pts, "
          f"max={subset['stop_dist'].max():.2f} pts")
    worst_trade = subset["trade_return"].min()
    print(f"  Worst single historical trade: {worst_trade:+.2f} pts (the binding risk event, not the mean)")
    print(f"  Illustrative risk-per-trade: {RISK_PER_TRADE_PCT*100:.0f}% of equity (a stated Stage 2 input, "
          f"not assumed in advance per 0.1)")
    print("  NOTE: capital/lot-value depends on the eventual XAU/USD deployment vehicle's own point-value")
    print("  convention (spot/CFD lot size), which is unresolved (RESEARCH_RULES.md 0.1's v17.0 rewrite -- no XAU/USD")
    print("  vehicle convention assumed in advance). Point-based risk figures above are the Stage 2 input;")
    print("  a dollar capital estimate requires that vehicle-specific conversion, a Stage 3 question (0.9).")


if __name__ == "__main__":
    main()
