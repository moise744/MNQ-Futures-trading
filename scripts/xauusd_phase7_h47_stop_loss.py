"""XAU/USD Phase 7 -- H47 execution layer, intraday stop-loss comparison.
Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE7_HYPOTHESIS_H47_STOP_LOSS_DESIGN.md`. Stage 2
execution-structure diagnostic on the already-validated H43-H47 entry
signal, NOT a new claim about signal existence. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import sharpe_ratio
from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range, resample

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2022-12-31"
DGS10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dgs10.csv"
DFII10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dfii10.csv"
FIXED_THRESHOLD = 0.0300  # H45's own dev-block 75th-percentile value, fixed
VOL_WINDOW = 20
STOP_MULTIPLES = [1.0, 1.5, 2.0]


def load_fred(path: Path, col: str) -> pd.Series:
    d = pd.read_csv(path, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")[col], errors="coerce").ffill().dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print(f"Loading gold {SAMPLE_START} -> {SAMPLE_END} (dev + validation combined, 2023+ holdout untouched)...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    gold_daily = resample(gold_df, "D")[["timestamp", "open", "high", "low", "close"]].reset_index(drop=True)

    dgs10 = load_fred(DGS10_PATH, "DGS10").resample("D").last().dropna()
    dfii10 = load_fred(DFII10_PATH, "DFII10").resample("D").last().dropna()
    breakeven = (dgs10 - dfii10).dropna().rename("breakeven")

    gold_daily["date"] = gold_daily["timestamp"].dt.normalize()
    # realized_vol computed on the FULL continuous daily series (not yet merged with breakeven) --
    # matches the vol-scaling diagnostic's own convention, uses every trading day for the rolling window
    gold_daily["_full_series_return"] = gold_daily["close"].diff()
    gold_daily["realized_vol"] = gold_daily["_full_series_return"].rolling(VOL_WINDOW).std().shift(1)  # causal

    be_df = breakeven.to_frame()
    be_df["date"] = be_df.index.normalize()
    merged = pd.merge(gold_daily, be_df[["date", "breakeven"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["breakeven_change"] = merged["breakeven"].diff()
    # gold_return/prior_close computed AFTER the merge, on the merged frame -- EXACTLY matches
    # H43-H47's own `merged["close"].diff()` convention (verified: this must be done post-merge,
    # not on the unmerged continuous series, to stay identical to every prior trial's construction)
    merged["prior_close"] = merged["close"].shift(1)
    merged["gold_return"] = merged["close"] - merged["prior_close"]

    valid = merged.dropna(subset=["breakeven_change", "gold_return", "realized_vol", "prior_close"]).reset_index(drop=True)
    valid = valid[valid["realized_vol"] > 0].reset_index(drop=True)
    subset = valid[valid["breakeven_change"].abs() >= FIXED_THRESHOLD].sort_values("date").reset_index(drop=True)
    print(f"Qualifying large-move days (fixed threshold {FIXED_THRESHOLD}): n={len(subset)}")

    trade_side = np.sign(subset["breakeven_change"])
    baseline_signed = trade_side * subset["gold_return"]
    boot_base = block_bootstrap_mean(baseline_signed.tolist(), block_size=1, n_bootstrap=2000, seed=0)
    sr_base = sharpe_ratio(baseline_signed.tolist())
    print(f"\nNO-STOP BASELINE: mean={boot_base.point_estimate:+.4f}  p={boot_base.p_value:.4f}  Sharpe={sr_base:+.4f}")

    print("\n" + "=" * 80)
    print("STOP-LOSS COMPARISON")
    print("=" * 80)
    for mult in STOP_MULTIPLES:
        stop_dist = mult * subset["realized_vol"]
        is_long = trade_side > 0
        # long: stopped if day's LOW <= prior_close - stop_dist; exit at stop level
        long_stop_level = subset["prior_close"] - stop_dist
        long_stopped = is_long & (subset["low"] <= long_stop_level)
        # short: stopped if day's HIGH >= prior_close + stop_dist; exit at stop level
        is_short = trade_side < 0
        short_stop_level = subset["prior_close"] + stop_dist
        short_stopped = is_short & (subset["high"] >= short_stop_level)

        stopped = long_stopped | short_stopped
        exit_price = subset["close"].copy()
        exit_price[long_stopped] = long_stop_level[long_stopped]
        exit_price[short_stopped] = short_stop_level[short_stopped]

        stopped_signed_return = trade_side * (exit_price - subset["prior_close"])
        boot = block_bootstrap_mean(stopped_signed_return.tolist(), block_size=1, n_bootstrap=2000, seed=0)
        sr = sharpe_ratio(stopped_signed_return.tolist())
        pct_stopped = 100 * stopped.mean()
        print(f"  {mult}x realized_vol stop: mean={boot.point_estimate:+.4f}  p={boot.p_value:.4f}  "
              f"Sharpe={sr:+.4f}  stopped_out={pct_stopped:.1f}%  "
              f"vs baseline Sharpe {'IMPROVES' if sr > sr_base else 'WORSENS'} ({sr_base:+.4f} -> {sr:+.4f})")


if __name__ == "__main__":
    main()
