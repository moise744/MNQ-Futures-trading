"""XAU/USD Phase 10 -- H43/H44/H45 PBO (Probability of Backtest Overfitting)
check. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE10_HYPOTHESIS_H43_PBO.md`. Diagnostic, NOT logged
against the variant budget, same convention as the CPCV check.
"""
from __future__ import annotations

import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.xauusd_corpus import load_range, resample

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2022-12-31"
DGS10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dgs10.csv"
DFII10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dfii10.csv"
N_GROUPS = 8
THRESHOLDS = {"V0_none": 0.0, "V1_median_0.02": 0.0200, "V2_quartile_0.03": 0.0300}


def load_fred(path: Path, col: str) -> pd.Series:
    d = pd.read_csv(path, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")[col], errors="coerce").ffill().dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def sharpe(returns: np.ndarray) -> float:
    if len(returns) < 3 or np.std(returns) == 0:
        return 0.0
    return float(np.mean(returns) / np.std(returns) * np.sqrt(252))


def main():
    print(f"Loading gold {SAMPLE_START} -> {SAMPLE_END} (dev + validation combined, 2023+ holdout untouched)...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    gold_daily = resample(gold_df, "D")[["timestamp", "close"]]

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
    valid["trade_side"] = np.sign(valid["breakeven_change"])
    valid["signed_return"] = valid["trade_side"] * valid["gold_return"]
    valid["abs_change"] = valid["breakeven_change"].abs()
    print(f"Full valid sample: n={len(valid)}")

    # Chronological block assignment on the FULL sample (shared time axis across variants)
    group_ids = np.array_split(np.arange(len(valid)), N_GROUPS)
    block_of = np.empty(len(valid), dtype=int)
    for g, idx in enumerate(group_ids):
        block_of[idx] = g
    valid["block"] = block_of

    variant_names = list(THRESHOLDS.keys())
    print(f"Variants: {variant_names}")
    for name, thr in THRESHOLDS.items():
        n = (valid["abs_change"] >= thr).sum()
        print(f"  {name} (thr={thr}): n={n}")

    splits = list(combinations(range(N_GROUPS), 4))
    print(f"\nC(8,4) = {len(splits)} combinatorial IS/OOS splits\n")

    logits = []
    is_best_counts = {name: 0 for name in variant_names}
    for is_blocks in splits:
        oos_blocks = tuple(b for b in range(N_GROUPS) if b not in is_blocks)
        is_mask = valid["block"].isin(is_blocks)
        oos_mask = valid["block"].isin(oos_blocks)

        is_sharpes = {}
        oos_sharpes = {}
        for name, thr in THRESHOLDS.items():
            qual_is = valid[is_mask & (valid["abs_change"] >= thr)]
            qual_oos = valid[oos_mask & (valid["abs_change"] >= thr)]
            is_sharpes[name] = sharpe(qual_is["signed_return"].to_numpy())
            oos_sharpes[name] = sharpe(qual_oos["signed_return"].to_numpy())

        # rank IS: 1=worst .. 3=best
        is_ranked = sorted(variant_names, key=lambda n: is_sharpes[n])
        is_rank = {n: i + 1 for i, n in enumerate(is_ranked)}
        oos_ranked = sorted(variant_names, key=lambda n: oos_sharpes[n])
        oos_rank = {n: i + 1 for i, n in enumerate(oos_ranked)}

        is_best = max(variant_names, key=lambda n: is_sharpes[n])
        is_best_counts[is_best] += 1
        oos_rank_of_is_best = oos_rank[is_best]

        rank_pct = oos_rank_of_is_best / (len(variant_names) + 1)
        logit = np.log(rank_pct / (1 - rank_pct))
        logits.append(logit)

    logits = np.array(logits)
    pbo = float(np.mean(logits <= 0))

    print("=" * 70)
    print("PBO RESULT")
    print("=" * 70)
    print(f"  IS-best variant frequency: {is_best_counts}")
    print(f"  Mean logit: {logits.mean():+.4f}")
    print(f"  Median logit: {np.median(logits):+.4f}")
    print(f"  PBO (fraction of splits with logit <= 0): {pbo:.4f}  ({int(np.sum(logits<=0))}/{len(logits)})")


if __name__ == "__main__":
    main()
