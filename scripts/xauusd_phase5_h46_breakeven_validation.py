"""XAU/USD Phase 5 -- Hypothesis H46 (breakeven-inflation/magnitude effect,
tested fresh on the 2019-2022 validation block). Implements EXACTLY the
frozen pre-registration in `reports/XAUUSD_PHASE5_HYPOTHESIS_H46_PREREGISTRATION.md`.
Nothing here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import deflated_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import load_all_trials, log_trial

SAMPLE_START = "2019-01-01"
SAMPLE_END = "2022-12-31"
DGS10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dgs10.csv"
DFII10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dfii10.csv"
FIXED_THRESHOLD = 0.0200  # H44's own dev-block median, carried over fixed, not re-derived
H43_WORST_CASE_COST = 1.5855
WORST_CASE_INFLATION = 1.0


def load_fred(path: Path, col: str) -> pd.Series:
    d = pd.read_csv(path, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")[col], errors="coerce").ffill().dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print(f"Loading gold {SAMPLE_START} -> {SAMPLE_END} (VALIDATION BLOCK, untouched by H43-H45)...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    gold_daily = resample(gold_df, "D")[["timestamp", "close", "spread"]]

    dgs10 = load_fred(DGS10_PATH, "DGS10").resample("D").last().dropna()
    dfii10 = load_fred(DFII10_PATH, "DFII10").resample("D").last().dropna()
    breakeven = (dgs10 - dfii10).dropna().rename("breakeven")

    gold_daily["date"] = gold_daily["timestamp"].dt.normalize()
    be_df = breakeven.to_frame()
    be_df["date"] = be_df.index.normalize()
    merged = pd.merge(gold_daily, be_df[["date", "breakeven"]], on="date", how="inner").sort_values("date").reset_index(drop=True)

    merged["breakeven_change"] = merged["breakeven"].diff()
    merged["gold_return"] = merged["close"].diff()
    merged["entry_spread"] = merged["spread"]
    merged["exit_spread"] = merged["spread"].shift(-1)
    valid = merged.dropna(subset=["breakeven_change", "gold_return"]).reset_index(drop=True)
    print(f"  Valid pairs in validation block: {len(valid):,}")

    subset = valid[valid["breakeven_change"].abs() > FIXED_THRESHOLD].reset_index(drop=True)
    print(f"  Subset with |breakeven_change| > {FIXED_THRESHOLD} (fixed dev-block threshold): n={len(subset):,}")

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY) -- correlation(breakeven_change, gold_return), validation block, fixed threshold")
    print("=" * 70)
    corr_result = block_bootstrap_correlation(
        subset["breakeven_change"].tolist(), subset["gold_return"].tolist(),
        block_size=1, n_bootstrap=2000, seed=0,
    )
    print(f"  n={corr_result.n_observations}  r={corr_result.point_estimate:+.4f}  "
          f"CI=[{corr_result.ci_low:+.4f}, {corr_result.ci_high:+.4f}]  p={corr_result.p_value:.4f}")

    supported = corr_result.significant_at_05 and corr_result.point_estimate > 0
    print(f"\n=== DECISION: H46 {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    logged_series = subset["gold_return"].tolist()
    if supported:
        print("\n" + "=" * 70)
        print("GATE 2 -- cost check (vs H43's own already-computed cost, not recomputed)")
        print("=" * 70)
        trade_side = np.sign(subset["breakeven_change"])
        signed_return = trade_side * subset["gold_return"]
        gate2 = block_bootstrap_mean(signed_return.tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  mean edge={gate2.point_estimate:+.4f}  vs H43's cost {H43_WORST_CASE_COST}")
        print(f"  Exceeds cost? {gate2.point_estimate > H43_WORST_CASE_COST}")
        logged_series = signed_return.tolist()

    trial = log_trial(
        hypothesis_id="XAU_H46_breakeven_magnitude_validation",
        description="H43/H44's own median-magnitude-conditioned breakeven-inflation effect, tested fresh on "
                    "the untouched 2019-2022 validation block using the dev block's own FIXED threshold "
                    "(0.0200, not re-derived) -- avoids cherry-picking, per H43's own explicit recommendation",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "fixed_threshold": FIXED_THRESHOLD},
        fold_or_split="validation_2019_2022",
        phase="5",
        n_bets=corr_result.n_observations,
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="1_day",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")

    print("\n" + "=" * 70)
    print("DSR CHECK (mandatory per standing requirement)")
    print("=" * 70)
    trials = load_all_trials()
    trial_sharpes = [sharpe_ratio(t.return_series) for t in trials if t.return_series and len(t.return_series) >= 3]
    n_trials = len(trials)
    if len(logged_series) >= 3 and np.std(logged_series) > 0:
        dsr = deflated_sharpe_ratio(logged_series, trial_sharpes, n_trials=n_trials)
        print(f"  H46 Sharpe = {dsr.sharpe_ratio:+.5f}")
        print(f"  DSR = {dsr.dsr:.4f}")


if __name__ == "__main__":
    main()
