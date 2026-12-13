"""Phase 10 -- H_S stop-design (naive vs. ATR) selection PBO. Fills a gap
found while reviewing H_S's own validation history: `PHASE10_HYPOTHESIS_
S_CPCV.md` explicitly states PBO was not run because "H_S has no tunable
parameters left" -- true of the SIGNAL construction (frozen at
pre-registration), but the STOP DESIGN was a genuine two-way comparison
decided by picking the historically better performer
(`PHASE8_HYPOTHESIS_S_ATR_STOP_COMPARISON.md`), exactly the scenario PBO
exists to stress-test -- the same logic already applied to Monday-RTH's
own V1/V2/V3 stop-design PBO
(`phase10_monday_rth_effect_full_validation.py`). Diagnostic Stage-2
validation on an already-closed comparison, not a new hypothesis test.
Not logged against the variant budget.
"""
from __future__ import annotations

from datetime import date
from itertools import combinations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.phase8_hypothesis_s_atr_stop_comparison import ATR_MULTIPLE, STOP_BUFFER_POINTS, wilder_atr
from scripts.phase8_hypothesis_s_full_correction_retest import MIN_GAP

N_GROUPS = 8


def sharpe(x: np.ndarray) -> float:
    if len(x) < 3 or x.std() == 0:
        return 0.0
    return float(x.mean() / x.std())


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023 (corrected construction)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    profile = build_corrected_ohlc_profile(minute)

    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]
    closes, highs, lows = profile["close"].to_numpy(), profile["high"].to_numpy(), profile["low"].to_numpy()
    profile["fwd_ret_5d"] = np.r_[closes[5:] - closes[:-5], [np.nan] * 5]
    fwd_min_low = np.full(len(profile), np.nan)
    for i in range(len(profile) - 5):
        fwd_min_low[i] = lows[i + 1:i + 6].min()
    profile["fwd_min_low_5d"] = fwd_min_low
    profile["atr"] = wilder_atr(highs, lows, closes, 14)

    raw = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw["row_idx"] = raw["date_only"].map(idx_by_date)
    sel, last = [], -np.inf
    for _, row in raw.iterrows():
        if row["row_idx"] - last >= MIN_GAP:
            sel.append(row)
            last = row["row_idx"]
    eff = pd.DataFrame(sel).reset_index(drop=True).dropna(subset=["fwd_ret_5d", "fwd_min_low_5d", "atr"])
    print(f"Effective bets (matches Hypothesis S's own n=141): {len(eff)}\n")

    eff["stop_naive"] = eff["low"] - STOP_BUFFER_POINTS
    eff["stop_atr"] = eff["close"] - ATR_MULTIPLE * eff["atr"]

    variant_returns = {}
    for label, stop_col in [("naive", "stop_naive"), ("atr", "stop_atr")]:
        stop_level = eff[stop_col].to_numpy()
        stop_dist = eff["close"].to_numpy() - stop_level
        would_stop = eff["fwd_min_low_5d"].to_numpy() <= stop_level
        pnl = np.where(would_stop, -stop_dist, eff["fwd_ret_5d"].to_numpy())
        variant_returns[label] = pnl

    m = len(eff)
    variant_names = list(variant_returns.keys())
    group_ids = np.array_split(np.arange(m), N_GROUPS)
    splits = list(combinations(range(N_GROUPS), N_GROUPS // 2))
    print(f"C({N_GROUPS},{N_GROUPS//2}) = {len(splits)} combinatorial IS/OOS splits (n={m} bets)\n")

    is_best_counts = {name: 0 for name in variant_names}
    logits = []
    for is_blocks in splits:
        is_idx = np.concatenate([group_ids[g] for g in is_blocks])
        oos_idx = np.concatenate([group_ids[g] for g in range(N_GROUPS) if g not in is_blocks])

        is_sharpes = {name: sharpe(variant_returns[name][is_idx]) for name in variant_names}
        oos_sharpes = {name: sharpe(variant_returns[name][oos_idx]) for name in variant_names}

        oos_ranked = sorted(variant_names, key=lambda n_: oos_sharpes[n_])
        oos_rank = {name: i + 1 for i, name in enumerate(oos_ranked)}

        is_best = max(variant_names, key=lambda n_: is_sharpes[n_])
        is_best_counts[is_best] += 1
        rank_pct = oos_rank[is_best] / (len(variant_names) + 1)
        logits.append(np.log(rank_pct / (1 - rank_pct)))

    logits = np.array(logits)
    pbo = float(np.mean(logits <= 0))

    print("=" * 70)
    print("PBO RESULT -- H_S stop-design (naive vs. ATR) selection")
    print("=" * 70)
    print(f"  Full-sample Sharpe: naive={sharpe(variant_returns['naive']):+.4f}  atr={sharpe(variant_returns['atr']):+.4f}")
    print(f"  IS-best variant frequency: {is_best_counts}")
    print(f"  Mean logit: {logits.mean():+.4f}   Median logit: {np.median(logits):+.4f}")
    print(f"  PBO (fraction of splits with logit <= 0): {pbo:.4f}  ({int(np.sum(logits<=0))}/{len(logits)})")

    print("\nDiagnostic Phase 10 strategy-validation pass. Not logged against the MNQ variant budget "
          "(assembled-strategy validation of an already-closed comparison, not a new hypothesis test).")


if __name__ == "__main__":
    main()
