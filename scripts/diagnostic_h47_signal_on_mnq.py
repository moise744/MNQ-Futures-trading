"""DIAGNOSTIC (not a pre-registered MNQ hypothesis, not logged against the
MNQ variant budget) -- sanity-checks whether H47's already-frozen
breakeven-inflation signal (built and validated for XAU/USD) produces a
genuine edge when applied, completely unchanged, to MNQ's own daily
returns. Prompted by an owner-reported TradingView result on MNQ that
looked surprisingly strong -- this tests whether that's a real effect or
spurious beta capture from MNQ's own multi-year uptrend, using this
project's own already-owned MNQ corpus (2020-01 through 2025-12) and the
EXACT SAME 0.0300 threshold H47 uses on gold, never re-derived for MNQ.

Includes a buy-and-hold MNQ baseline for direct comparison -- if the
signal's own edge is similar in size to just being long MNQ the whole
time, that's strong evidence of beta capture, not a real signal.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.deflated_sharpe import sharpe_ratio
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

FIXED_THRESHOLD = 0.0300  # H47's own frozen value, from XAU/USD's 2008-2018 dev block -- NOT re-derived here
DGS10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dgs10.csv"
DFII10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dfii10.csv"
MNQ_TICK_VALUE_USD = 0.50
MNQ_TICK_SIZE_POINTS = 0.25


def load_fred(path: Path, col: str) -> pd.Series:
    d = pd.read_csv(path, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")[col], errors="coerce").ffill().dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print("Loading MNQ continuous front-month daily bars, full owned range 2020-01 to 2025-12...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2025, 12, 31), roll_adjust=True)
    daily = minute.resample("1D").agg({"close": "last"}).dropna().reset_index()
    daily.columns = ["date", "close"]
    daily["date"] = pd.to_datetime(daily["date"]).dt.tz_localize(None) if daily["date"].dt.tz is None else daily["date"]
    daily["date"] = daily["date"].dt.tz_localize("UTC") if daily["date"].dt.tz is None else daily["date"]
    print(f"  {len(daily)} MNQ daily bars")

    dgs10 = load_fred(DGS10_PATH, "DGS10").resample("D").last().dropna()
    dfii10 = load_fred(DFII10_PATH, "DFII10").resample("D").last().dropna()
    breakeven = (dgs10 - dfii10).dropna().rename("breakeven")

    be_df = breakeven.to_frame()
    be_df["date"] = be_df.index.normalize()
    daily["date"] = daily["date"].dt.normalize()
    merged = pd.merge(daily, be_df[["date", "breakeven"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["breakeven_change"] = merged["breakeven"].diff()
    merged["mnq_return"] = merged["close"].diff()
    valid = merged.dropna(subset=["breakeven_change", "mnq_return"]).reset_index(drop=True)
    print(f"  Valid merged pairs (MNQ trading days with a matching FRED breakeven reading): {len(valid)}")

    subset = valid[valid["breakeven_change"].abs() >= FIXED_THRESHOLD].sort_values("date").reset_index(drop=True)
    print(f"\nQualifying days (fixed threshold {FIXED_THRESHOLD}, same as H47 on gold): n={len(subset)}")

    print("\n" + "=" * 70)
    print("CORRELATION -- breakeven_change vs MNQ's own daily return")
    print("=" * 70)
    corr = block_bootstrap_correlation(subset["breakeven_change"].tolist(), subset["mnq_return"].tolist(),
                                        block_size=1, n_bootstrap=2000, seed=0)
    print(f"  n={corr.n_observations}  r={corr.point_estimate:+.4f}  "
          f"CI=[{corr.ci_low:+.4f},{corr.ci_high:+.4f}]  p={corr.p_value:.4f}")

    trade_side = np.sign(subset["breakeven_change"])
    signed_return = trade_side * subset["mnq_return"]
    gate2 = block_bootstrap_mean(signed_return.tolist(), block_size=1, n_bootstrap=2000, seed=0)
    sr = sharpe_ratio(signed_return.tolist())
    print(f"\n  Mean signed edge (signal trades, points): {gate2.point_estimate:+.4f}  p={gate2.p_value:.4f}  "
          f"Sharpe={sr:+.4f}")
    print(f"  In dollars (1 contract, tick value ${MNQ_TICK_VALUE_USD}/${MNQ_TICK_SIZE_POINTS}pt): "
          f"${gate2.point_estimate * (MNQ_TICK_VALUE_USD/MNQ_TICK_SIZE_POINTS):+.2f} per trade")

    print("\n" + "=" * 70)
    print("BASELINE -- long-only MNQ signal days (does direction even matter, or is this just beta?)")
    print("=" * 70)
    long_only_return = subset["mnq_return"]  # pretend every qualifying day was a long, ignore direction
    boot_long = block_bootstrap_mean(long_only_return.tolist(), block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Mean return if ALWAYS LONG on qualifying days (ignoring signal direction): "
          f"{boot_long.point_estimate:+.4f}  p={boot_long.p_value:.4f}")

    print("\n" + "=" * 70)
    print("BASELINE -- buy-and-hold MNQ over the full sample period (pure beta)")
    print("=" * 70)
    total_bh_return = valid["close"].iloc[-1] - valid["close"].iloc[0]
    n_days = len(valid)
    mean_daily_bh = total_bh_return / n_days
    print(f"  Full-period buy-and-hold: {total_bh_return:+.2f} points over {n_days} days "
          f"(mean {mean_daily_bh:+.4f} pts/day)")
    print(f"  Signal's own per-trade edge ({gate2.point_estimate:+.4f}) vs full-period daily buy-hold drift "
          f"({mean_daily_bh:+.4f}): ratio = {gate2.point_estimate/mean_daily_bh if mean_daily_bh != 0 else float('nan'):.2f}x")

    print("\n" + "=" * 70)
    print("HONEST READ")
    print("=" * 70)
    print("  If the signal's mean edge is only modestly larger than the always-long baseline and the")
    print("  buy-and-hold daily drift, this is consistent with beta capture (MNQ's own uptrend), not a")
    print("  genuine breakeven-inflation effect on Nasdaq futures. If the signal's edge is much larger")
    print("  than both baselines AND the correlation itself is significant, that would be a genuinely")
    print("  new, unresearched finding worth taking seriously (though NOT yet validated by this")
    print("  project's full toolkit -- CPCV/DSR/PBO -- which this diagnostic does not run).")


if __name__ == "__main__":
    main()
