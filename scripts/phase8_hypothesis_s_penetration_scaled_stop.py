"""Phase 8 follow-up: a stop that scales with the specific breakout's own
Value-Area penetration depth, vs. the already-tested naive, pure-ATR, and
hybrid stops for Hypothesis S.

Directly answers the last remaining "Untested stop-design follow-up" flagged
at the end of `reports/PHASE8_HYPOTHESIS_S_ATR_STOP_COMPARISON.md` and
restated in `reports/PHASE8_HYPOTHESIS_S_HYBRID_STOP_COMPARISON.md`: "a
stop that scales with the specific breakout's own penetration depth."

Mechanism for this specific design: how far the breakout day's close falls
BELOW the prior Value Area Low (the "penetration") is itself a
mechanism-relevant quantity, distinct from the day's own trading range
(ATR) or a fixed buffer -- a deep penetration may indicate a larger
dislocation that needs more room to resolve, while a shallow one may not.
Stop distance = max(STOP_BUFFER, PENETRATION_MULTIPLE x penetration).

Diagnostic Stage 2 engineering on an already-validated mechanism, not a
new Phase 5 hypothesis -- not logged against the variant budget, same
convention as the other Phase 8 follow-ups.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MIN_GAP = 5
STOP_BUFFER_POINTS = 5.0
PENETRATION_MULTIPLE = 2.0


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

    closes = profile["close"].to_numpy()
    lows = profile["low"].to_numpy()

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
        subset=["fwd_ret_5d", "fwd_min_low_5d"])
    print(f"Effective bets: {len(eff_sample)}\n")

    eff_sample["penetration"] = eff_sample["prior_val"] - eff_sample["close"]
    print("Penetration depth distribution (points below prior VAL):")
    print(eff_sample["penetration"].describe().round(2).to_string())
    print()

    naive_dist = eff_sample["close"] - (eff_sample["low"] - STOP_BUFFER_POINTS)
    penetration_dist = np.maximum(STOP_BUFFER_POINTS, PENETRATION_MULTIPLE * eff_sample["penetration"])

    eff_sample["stop_naive"] = eff_sample["close"] - naive_dist
    eff_sample["stop_penetration"] = eff_sample["close"] - penetration_dist

    print(f"Median stop distance: naive={naive_dist.median():.2f}  "
          f"penetration-scaled ({PENETRATION_MULTIPLE}x)={penetration_dist.median():.2f} pts")
    corr = eff_sample["penetration"].corr(pd.Series(penetration_dist, index=eff_sample.index))
    print(f"(penetration-scaled stop distance is by construction driven by penetration; "
          f"median penetration itself = {eff_sample['penetration'].median():.2f} pts)\n")

    results = {}
    for label, stop_col in [("No stop", None), ("Naive (day-low - 1 bucket)", "stop_naive"),
                             (f"Penetration-scaled ({PENETRATION_MULTIPLE}x penetration)", "stop_penetration")]:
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
        print(f"{label:<45} mean={mean:>+8.2f}  std={std:>8.2f}  SR/bet={sharpe_per_bet:>7.4f}  "
              f"worst={pnl.min():>+9.2f}  stopped_frac={stopped_frac:>6.1%}  med_dist={med_dist:>7.2f}")

    print("\n=== Capital requirement (2% max risk/trade, $2.00/point MNQ) at each design's median stop distance ===")
    for label, stop_col in [("Naive", "stop_naive"), ("Penetration-scaled", "stop_penetration")]:
        med_dist_pts = (eff_sample["close"] - eff_sample[stop_col]).median()
        risk_per_contract_usd = med_dist_pts * 2.0
        capital_for_1_contract = risk_per_contract_usd / 0.02
        print(f"  {label:<20} median stop={med_dist_pts:>7.2f}pt, risk/contract=${risk_per_contract_usd:>9,.2f}, "
              f"capital for 1 contract (2% risk)=${capital_for_1_contract:>10,.2f}")

    print("\nDiagnostic (Phase 8 follow-up). Not logged against the variant budget.")


if __name__ == "__main__":
    main()
