"""XAU/USD Phase 7 -- H43/H46 volatility-scaled position sizing diagnostic.
Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE7_HYPOTHESIS_H43_VOL_SCALING.md`. Stage 2 execution-layer
engineering on an already-established relationship (H43->H44->H46->CPCV) --
not a new claim about whether the relationship exists. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import deflated_sharpe_ratio, sharpe_ratio
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import load_all_trials, log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2022-12-31"
DGS10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dgs10.csv"
DFII10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dfii10.csv"
FIXED_THRESHOLD = 0.0200  # H44's own dev-block median, fixed, not re-derived
VOL_WINDOW = 20


def load_fred(path: Path, col: str) -> pd.Series:
    d = pd.read_csv(path, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")[col], errors="coerce").ffill().dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print(f"Loading gold {SAMPLE_START} -> {SAMPLE_END} (dev + validation combined, 2023+ holdout untouched)...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    gold_daily = resample(gold_df, "D")[["timestamp", "close"]].reset_index(drop=True)

    dgs10 = load_fred(DGS10_PATH, "DGS10").resample("D").last().dropna()
    dfii10 = load_fred(DFII10_PATH, "DFII10").resample("D").last().dropna()
    breakeven = (dgs10 - dfii10).dropna().rename("breakeven")

    gold_daily["date"] = gold_daily["timestamp"].dt.normalize()
    gold_daily["gold_return"] = gold_daily["close"].diff()
    # trailing 20-day realized vol, causal: as of the day BEFORE each signal day
    gold_daily["realized_vol"] = gold_daily["gold_return"].rolling(VOL_WINDOW).std().shift(1)

    be_df = breakeven.to_frame()
    be_df["date"] = be_df.index.normalize()
    merged = pd.merge(gold_daily, be_df[["date", "breakeven"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["breakeven_change"] = merged["breakeven"].diff()
    valid = merged.dropna(subset=["breakeven_change", "gold_return", "realized_vol"]).reset_index(drop=True)
    valid = valid[valid["realized_vol"] > 0].reset_index(drop=True)

    subset = valid[valid["breakeven_change"].abs() > FIXED_THRESHOLD].sort_values("date").reset_index(drop=True)
    print(f"Qualifying large-move days (fixed threshold {FIXED_THRESHOLD}): n={len(subset)}")

    trade_side = np.sign(subset["breakeven_change"])
    unscaled_return = (trade_side * subset["gold_return"]).tolist()

    target_vol = subset["realized_vol"].mean()
    scale = target_vol / subset["realized_vol"]
    vol_scaled_return = (trade_side * subset["gold_return"] * scale).tolist()

    print(f"\ntarget_vol (sample mean realized_vol) = {target_vol:.4f}")
    print(f"scale factor: min={scale.min():.3f}  median={scale.median():.3f}  max={scale.max():.3f}")

    unscaled_sharpe = sharpe_ratio(unscaled_return)
    scaled_sharpe = sharpe_ratio(vol_scaled_return)
    print(f"\nUnscaled Sharpe (full 2008-2022 subset, for reference): {unscaled_sharpe:+.5f}")
    print(f"Vol-scaled Sharpe:                                        {scaled_sharpe:+.5f}")

    trial = log_trial(
        hypothesis_id="XAU_H43_vol_scaled_sizing",
        description="H43/H44/H46's own median-magnitude-conditioned breakeven-inflation effect, full "
                    "2008-2022 combined period, fixed 0.0200 threshold -- position size scaled by "
                    "(sample-mean trailing-20d realized vol / that day's own trailing-20d realized vol), "
                    "a standard inverse-vol position-sizing transform, testing whether the DSR tension is "
                    "an artifact of unscaled exposure to gold's own time-varying volatility",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "fixed_threshold": FIXED_THRESHOLD,
                    "vol_window": VOL_WINDOW},
        fold_or_split="combined_2008_2022_vol_scaled",
        phase="7",
        n_bets=len(vol_scaled_return),
        sharpe_ratio=None,
        return_series=vol_scaled_return,
        return_series_horizon="1_day",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")

    print("\n" + "=" * 70)
    print("DSR CHECK (mandatory per standing requirement)")
    print("=" * 70)
    trials = load_all_trials()
    trial_sharpes = [sharpe_ratio(t.return_series) for t in trials if t.return_series and len(t.return_series) >= 3]
    n_trials = len(trials)
    if len(vol_scaled_return) >= 3 and np.std(vol_scaled_return) > 0:
        dsr = deflated_sharpe_ratio(vol_scaled_return, trial_sharpes, n_trials=n_trials)
        print(f"  Vol-scaled Sharpe = {dsr.sharpe_ratio:+.5f}")
        print(f"  DSR = {dsr.dsr:.6f}")
        print(f"  (unscaled H43/H46-style Sharpe on this same period was {unscaled_sharpe:+.5f} for comparison)")


if __name__ == "__main__":
    main()
