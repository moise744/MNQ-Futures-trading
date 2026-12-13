"""XAU/USD Phase 6 -- H43 magnitude-conditioning follow-up (does the
breakeven-inflation edge concentrate on large-move days). Implements
EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE6_HYPOTHESIS_H43_MAGNITUDE_CONDITIONING.md`. Reuses
H43's own sample and construction exactly. Nothing here may be adjusted
based on the result (RESEARCH_RULES.md 0.20).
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
H43_WORST_CASE_COST = 1.5855  # from reports/XAUUSD_PHASE5_HYPOTHESIS_H43_RESULTS.md, not recomputed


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
    print(f"  Valid pairs (matches H43's own 2,869): {len(valid):,}")

    valid["abs_change"] = valid["breakeven_change"].abs()
    median_mag = valid["abs_change"].median()
    print(f"  Median |breakeven_change|: {median_mag:.4f}")
    above = valid[valid["abs_change"] > median_mag]
    below = valid[valid["abs_change"] <= median_mag]
    print(f"  Above-median (large moves): n={len(above):,}   Below-median (small moves): n={len(below):,}")

    res_above = block_bootstrap_correlation(above["breakeven_change"].tolist(), above["gold_return"].tolist(),
                                             block_size=1, n_bootstrap=2000, seed=0)
    res_below = block_bootstrap_correlation(below["breakeven_change"].tolist(), below["gold_return"].tolist(),
                                             block_size=1, n_bootstrap=2000, seed=0)

    print("\n" + "=" * 70)
    print("REGIME SPLIT (Phase 6, diagnostic) -- above-median vs below-median |breakeven_change|")
    print("=" * 70)
    print(f"  ABOVE-median: n={res_above.n_observations}  r={res_above.point_estimate:+.4f}  "
          f"CI=[{res_above.ci_low:+.4f},{res_above.ci_high:+.4f}]  p={res_above.p_value:.4f}")
    print(f"  BELOW-median: n={res_below.n_observations}  r={res_below.point_estimate:+.4f}  "
          f"CI=[{res_below.ci_low:+.4f},{res_below.ci_high:+.4f}]  p={res_below.p_value:.4f}")

    # Implied trading rule for the above-median group, to check against H43's own cost figure
    trade_side_above = np.sign(above["breakeven_change"])
    signed_return_above = trade_side_above * above["gold_return"]
    mean_edge_above = signed_return_above.mean()
    print(f"\n  Above-median implied mean edge: {mean_edge_above:+.4f}  vs H43's own cost {H43_WORST_CASE_COST}")

    above_significant = res_above.p_value < 0.05 and res_above.point_estimate > 0
    above_clears_cost = mean_edge_above > H43_WORST_CASE_COST
    if above_significant and above_clears_cost:
        finding = "GENUINE ECONOMICALLY MEANINGFUL CONCENTRATION (still requires its own full re-validation before any Category C claim)"
    elif above_significant:
        finding = "CONCENTRATES/SIGNIFICANT BUT STILL SHORT OF COST"
    else:
        finding = "NO MEANINGFUL CONCENTRATION FOUND"
    print(f"\n  {finding}")

    trial = log_trial(
        hypothesis_id="XAU_H44_h43_magnitude_conditioning",
        description="H43 (breakeven inflation vs gold) conditioned on |breakeven_change| magnitude, median "
                    "split -- Phase 6 regime-discovery follow-up, analogous to H35's conditioning of H27",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "conditioning": "abs_breakeven_change",
                     "split": "median"},
        fold_or_split="development_2008_2018",
        phase="6",
        n_bets=len(above),
        sharpe_ratio=None,
        return_series=signed_return_above.tolist(),
        return_series_horizon="1_day",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
