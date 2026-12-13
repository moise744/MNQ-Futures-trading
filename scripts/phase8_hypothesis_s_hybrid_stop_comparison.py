"""Phase 8 follow-up: hybrid (structural stop with an ATR-based minimum
floor) vs. the already-tested naive and pure-ATR stops for Hypothesis S.

Directly answers the "Untested stop-design follow-ups" flagged at the end
of `reports/PHASE8_HYPOTHESIS_S_ATR_STOP_COMPARISON.md`: "a hybrid
(structural stop with an ATR-based minimum floor)". Motivated by that
report's own diagnosis of WHY the naive stop underperforms: it is
"triggered by exactly the behavior the mechanism predicts (probes often
deepen before reverting) -- it is too tight relative to the mechanism's own
dynamics". The hybrid tests whether directly fixing that specific failure
mode (widen the stop only when the naive level is already tighter than a
volatility floor, rather than uniformly doubling every stop's distance the
way the pure-2.0x-ATR stop does) can recover most of the ATR stop's
risk-adjusted improvement at a smaller capital cost than the full 2.0x ATR
stop needs.

Floor multiple chosen (1.0x14-day ATR) is half of the already-tested 2.0x
multiple -- a natural, non-arbitrary midpoint between "no floor" (naive)
and "always 2.0x" (pure ATR), not a search across many candidate floors.

Diagnostic, not logged against the variant budget (same convention as the
two prior stop-comparison follow-ups this extends).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT
from scripts.phase8_hypothesis_s_atr_stop_comparison import wilder_atr

MIN_GAP = 5
STOP_BUFFER_POINTS = 5.0
ATR_PERIOD = 14
ATR_MULTIPLE = 2.0
HYBRID_FLOOR_MULTIPLE = 1.0


def main():
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()
    minute["date_only"] = minute.index.date

    records = []
    for day, g in minute.groupby("date_only"):
        if len(g) < 30:
            continue
        poc, vah, val = compute_value_area(g["close"].to_numpy(), g["volume"].to_numpy(), BUCKET_SIZE, VALUE_AREA_PCT)
        if poc is None:
            continue
        records.append({"date_only": day, "val": val, "close": g["close"].iloc[-1],
                         "low": g["low"].min(), "high": g["high"].max()})
    profile = pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)
    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]

    highs = profile["high"].to_numpy()
    lows = profile["low"].to_numpy()
    closes = profile["close"].to_numpy()

    atr = wilder_atr(highs, lows, closes, ATR_PERIOD)
    profile["atr"] = np.r_[np.nan, atr[:-1]]  # causal, matches the original comparison exactly

    fwd_min_low = np.full(len(profile), np.nan)
    fwd_exit_close = np.full(len(profile), np.nan)
    for i in range(len(profile) - 5):
        fwd_min_low[i] = lows[i + 1:i + 6].min()
        fwd_exit_close[i] = closes[i + 5]
    profile["fwd_min_low_5d"] = fwd_min_low
    profile["fwd_ret_5d"] = fwd_exit_close - closes

    raw_sample = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    profile_idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw_sample["row_idx"] = raw_sample["date_only"].map(profile_idx_by_date)

    selected_rows = []
    last_taken_idx = -np.inf
    for _, row in raw_sample.iterrows():
        if row["row_idx"] - last_taken_idx >= MIN_GAP:
            selected_rows.append(row)
            last_taken_idx = row["row_idx"]
    eff_sample = pd.DataFrame(selected_rows).reset_index(drop=True).dropna(
        subset=["fwd_ret_5d", "fwd_min_low_5d", "atr"])
    print(f"Effective bets with ATR available: {len(eff_sample)}\n")

    naive_dist = eff_sample["close"] - (eff_sample["low"] - STOP_BUFFER_POINTS)
    atr_dist = ATR_MULTIPLE * eff_sample["atr"]
    hybrid_floor_dist = HYBRID_FLOOR_MULTIPLE * eff_sample["atr"]
    hybrid_dist = np.maximum(naive_dist, hybrid_floor_dist)

    eff_sample["stop_naive"] = eff_sample["close"] - naive_dist
    eff_sample["stop_atr"] = eff_sample["close"] - atr_dist
    eff_sample["stop_hybrid"] = eff_sample["close"] - hybrid_dist

    n_widened = (hybrid_dist > naive_dist).sum()
    print(f"Hybrid stop widened the naive level on {n_widened}/{len(eff_sample)} "
          f"({n_widened/len(eff_sample):.1%}) of bets (naive already exceeded the "
          f"{HYBRID_FLOOR_MULTIPLE}x ATR floor on the rest)")
    print(f"Median stop distance: naive={naive_dist.median():.2f}  "
          f"hybrid={hybrid_dist.median():.2f}  pure-ATR={atr_dist.median():.2f} pts\n")

    results = {}
    for label, stop_col in [("No stop", None), ("Naive (day-low - 1 bucket)", "stop_naive"),
                             (f"Pure ATR ({ATR_MULTIPLE}x{ATR_PERIOD}d)", "stop_atr"),
                             (f"Hybrid (naive, floor={HYBRID_FLOOR_MULTIPLE}x{ATR_PERIOD}d ATR)", "stop_hybrid")]:
        if stop_col is None:
            pnl = eff_sample["fwd_ret_5d"].to_numpy()
            stopped_frac = 0.0
            med_dist = np.nan
        else:
            stop_level = eff_sample[stop_col].to_numpy()
            stop_dist = eff_sample["close"].to_numpy() - stop_level
            would_stop = eff_sample["fwd_min_low_5d"].to_numpy() <= stop_level
            pnl = np.where(would_stop, -stop_dist, eff_sample["fwd_ret_5d"].to_numpy())
            stopped_frac = would_stop.mean()
            med_dist = np.median(stop_dist)
        mean, std = pnl.mean(), pnl.std(ddof=1)
        sharpe_per_bet = mean / std if std > 0 else np.nan
        results[label] = (mean, std, sharpe_per_bet, pnl.min(), stopped_frac, med_dist)
        print(f"{label:<42} mean={mean:>+8.2f}  std={std:>8.2f}  SR/bet={sharpe_per_bet:>7.4f}  "
              f"worst={pnl.min():>+9.2f}  stopped_frac={stopped_frac:>6.1%}  med_dist={med_dist:>7.2f}")

    print("\n=== Capital requirement (2% max risk/trade, $2.00/point MNQ) at each design's median stop distance ===")
    for label, stop_col in [("Naive", "stop_naive"), (f"Pure ATR ({ATR_MULTIPLE}x)", "stop_atr"),
                             ("Hybrid", "stop_hybrid")]:
        med_dist_pts = (eff_sample["close"] - eff_sample[stop_col]).median()
        risk_per_contract_usd = med_dist_pts * 2.0
        for capital in (10_000, 25_000, 50_000):
            contracts = (capital * 0.02) / risk_per_contract_usd
            print(f"  {label:<20} @ ${capital:>6,}: median stop={med_dist_pts:>7.2f}pt, "
                  f"risk/contract=${risk_per_contract_usd:>9,.2f}, contracts={contracts:.3f}")

    print("\nDiagnostic (Phase 8 follow-up). Not logged against the variant budget.")


if __name__ == "__main__":
    main()
