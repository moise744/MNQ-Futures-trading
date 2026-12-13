"""XAU/USD Phase 6 -- H45 (top-quartile magnitude conditioning, does the
H43/H44 concentration strengthen further). Implements EXACTLY the frozen
pre-registration in `reports/XAUUSD_PHASE6_HYPOTHESIS_H45_EXTREME_MAGNITUDE.md`.
Last magnitude-threshold variant on this candidate, per its own frozen
design. Nothing here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
DGS10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dgs10.csv"
DFII10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dfii10.csv"
H43_WORST_CASE_COST = 1.5855
TOP_QUARTILE = 0.75


def load_fred(path: Path, col: str) -> pd.Series:
    d = pd.read_csv(path, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")[col], errors="coerce").ffill().dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print(f"Loading gold {SAMPLE_START} -> {SAMPLE_END}...")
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
    valid = merged.dropna(subset=["breakeven_change", "gold_return"]).reset_index(drop=True)
    print(f"  Valid pairs (matches H43/H44's own 2,869): {len(valid):,}")

    valid["abs_change"] = valid["breakeven_change"].abs()
    threshold = valid["abs_change"].quantile(TOP_QUARTILE)
    print(f"  {TOP_QUARTILE*100:.0f}th percentile of |breakeven_change|: {threshold:.4f}")
    top = valid[valid["abs_change"] >= threshold]
    print(f"  Top-quartile group: n={len(top):,}")

    res_top = block_bootstrap_correlation(top["breakeven_change"].tolist(), top["gold_return"].tolist(),
                                           block_size=1, n_bootstrap=2000, seed=0)
    print("\n" + "=" * 70)
    print("TOP-QUARTILE |breakeven_change| GROUP")
    print("=" * 70)
    print(f"  n={res_top.n_observations}  r={res_top.point_estimate:+.4f}  "
          f"CI=[{res_top.ci_low:+.4f},{res_top.ci_high:+.4f}]  p={res_top.p_value:.4f}")

    trade_side_top = np.sign(top["breakeven_change"])
    signed_return_top = trade_side_top * top["gold_return"]
    mean_edge_top = signed_return_top.mean()
    print(f"\n  Top-quartile implied mean edge: {mean_edge_top:+.4f}  vs H43's own cost {H43_WORST_CASE_COST}")

    significant = res_top.p_value < 0.05 and res_top.point_estimate > 0
    clears_cost = mean_edge_top > H43_WORST_CASE_COST
    if significant and clears_cost:
        finding = "GENUINE ECONOMICALLY MEANINGFUL CONCENTRATION (still requires its own full re-validation before any Category C claim)"
    elif significant:
        finding = "CONCENTRATES/SIGNIFICANT BUT STILL SHORT OF COST"
    else:
        finding = "NO FURTHER CONCENTRATION FOUND AT THIS THRESHOLD"
    print(f"\n  {finding}")

    print(f"\n=== Comparison across thresholds ===")
    print(f"  Pooled (H43):       n=2869  r=+0.0647  p=0.0072  implied_edge=0.5748")
    print(f"  Above-median (H44): n=1427  r=+0.0847  p=0.0020  implied_edge=1.2842")
    print(f"  Top-quartile (H45): n={res_top.n_observations}  r={res_top.point_estimate:+.4f}  "
          f"p={res_top.p_value:.4f}  implied_edge={mean_edge_top:.4f}")

    trial = log_trial(
        hypothesis_id="XAU_H45_h43_extreme_magnitude_conditioning",
        description="H43 (breakeven inflation vs gold) conditioned on top-quartile |breakeven_change|, the "
                    "last magnitude-threshold variant on this candidate per its own frozen design -- follows "
                    "up on H44's own disclosed next step",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "conditioning": "abs_breakeven_change",
                     "split": "top_quartile"},
        fold_or_split="development_2008_2018",
        phase="6",
        n_bets=len(top),
        sharpe_ratio=None,
        return_series=signed_return_top.tolist(),
        return_series_horizon="1_day",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
