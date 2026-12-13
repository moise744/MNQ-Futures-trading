"""XAU/USD Phase 10 -- H47 assembled-series PBO across the 4 execution-
design (stop-loss) variants. Implements EXACTLY the frozen pre-registration
in `reports/XAUUSD_PHASE10_HYPOTHESIS_H47_ASSEMBLED_PBO.md`. Diagnostic,
NOT logged against the variant budget.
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
FIXED_THRESHOLD = 0.0300
VOL_WINDOW = 20
N_GROUPS = 8
STOP_VARIANTS = {"no_stop": None, "1.0x": 1.0, "1.5x": 1.5, "2.0x": 2.0}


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
    print(f"Loading gold {SAMPLE_START} -> {SAMPLE_END}...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    gold_daily = resample(gold_df, "D")[["timestamp", "open", "high", "low", "close"]].reset_index(drop=True)

    dgs10 = load_fred(DGS10_PATH, "DGS10").resample("D").last().dropna()
    dfii10 = load_fred(DFII10_PATH, "DFII10").resample("D").last().dropna()
    breakeven = (dgs10 - dfii10).dropna().rename("breakeven")

    gold_daily["date"] = gold_daily["timestamp"].dt.normalize()
    gold_daily["_r"] = gold_daily["close"].diff()
    gold_daily["realized_vol"] = gold_daily["_r"].rolling(VOL_WINDOW).std().shift(1)

    be_df = breakeven.to_frame()
    be_df["date"] = be_df.index.normalize()
    merged = pd.merge(gold_daily, be_df[["date", "breakeven"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["breakeven_change"] = merged["breakeven"].diff()
    merged["prior_close"] = merged["close"].shift(1)

    valid = merged.dropna(subset=["breakeven_change", "realized_vol", "prior_close"]).reset_index(drop=True)
    valid = valid[valid["realized_vol"] > 0].reset_index(drop=True)
    subset = valid[valid["breakeven_change"].abs() >= FIXED_THRESHOLD].sort_values("date").reset_index(drop=True)
    print(f"Qualifying trade days: n={len(subset)}")

    trade_side = np.sign(subset["breakeven_change"])

    # precompute each variant's own signed trade-return series, aligned to `subset`'s own row index
    variant_returns = {}
    for name, mult in STOP_VARIANTS.items():
        if mult is None:
            ret = trade_side * (subset["close"] - subset["prior_close"])
        else:
            stop_dist = mult * subset["realized_vol"]
            is_long = trade_side > 0
            is_short = trade_side < 0
            long_stop = subset["prior_close"] - stop_dist
            short_stop = subset["prior_close"] + stop_dist
            long_stopped = is_long & (subset["low"] <= long_stop)
            short_stopped = is_short & (subset["high"] >= short_stop)
            exit_price = subset["close"].copy()
            exit_price[long_stopped] = long_stop[long_stopped]
            exit_price[short_stopped] = short_stop[short_stopped]
            ret = trade_side * (exit_price - subset["prior_close"])
        variant_returns[name] = ret.reset_index(drop=True)

    group_ids = np.array_split(np.arange(len(subset)), N_GROUPS)
    splits = list(combinations(range(N_GROUPS), 4))
    print(f"C(8,4) = {len(splits)} combinatorial IS/OOS splits\n")

    variant_names = list(STOP_VARIANTS.keys())
    logits = []
    is_best_counts = {name: 0 for name in variant_names}
    for is_blocks in splits:
        is_idx = np.concatenate([group_ids[g] for g in is_blocks])
        oos_idx = np.concatenate([group_ids[g] for g in range(N_GROUPS) if g not in is_blocks])

        is_sharpes = {name: sharpe(variant_returns[name].iloc[is_idx].to_numpy()) for name in variant_names}
        oos_sharpes = {name: sharpe(variant_returns[name].iloc[oos_idx].to_numpy()) for name in variant_names}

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
    print("PBO RESULT -- execution-design (stop-loss) variant selection")
    print("=" * 70)
    print(f"  IS-best variant frequency: {is_best_counts}")
    print(f"  Mean logit: {logits.mean():+.4f}")
    print(f"  Median logit: {np.median(logits):+.4f}")
    print(f"  PBO (fraction of splits with logit <= 0): {pbo:.4f}  ({int(np.sum(logits<=0))}/{len(logits)})")


if __name__ == "__main__":
    main()
