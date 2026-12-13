"""Correction check on Hypothesis R: the formal trial (trial 43) logged 394
raw `breakout_down` daily occurrences as its bet count, but 76% of
consecutive occurrences have overlapping 5-day forward-return windows (42%
are literally back-to-back trading days) -- these are NOT 394 independent
bets, and using the raw count directly inflated the annualized Sharpe ratio
fed into the aggregate DSR script (RESEARCH_RULES.md 0.5's "bets not raw count"
discipline, violated in the original trial-43 log entry).

Fix: greedily select non-overlapping breakout_down occurrences -- once a
bet is taken, the next eligible bet must start at least 5 trading days
later (its forward-return window must not overlap the current bet's). This
also maps onto a more operationally realistic "one position at a time"
interpretation, not just a statistical fix.

Recomputes the 1d/5d significance under this de-clustered bet set (does
H_R's pre-registered decision rule still hold?) and reports the corrected
effective bet count for a corrected DSR estimate. This is a post-hoc
integrity check on an already-logged trial, not a new hypothesis variant --
no new pre-registration, no new variant-budget trial.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
MIN_GAP = 5  # trading days -- matches the 5d arm's own horizon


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
        records.append({"date_only": day, "val": val, "close": g["close"].iloc[-1]})
    profile = pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)
    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]

    closes = profile["close"].to_numpy()
    profile["fwd_ret_1d"] = np.r_[closes[1:] - closes[:-1], [np.nan]]
    profile["fwd_ret_5d"] = np.r_[closes[5:] - closes[:-5], [np.nan] * 5]

    raw_sample = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    print(f"Raw breakout_down occurrences: {len(raw_sample)}")

    # Greedy non-overlapping bet selection, keyed on row position (trading-day index) in `profile`.
    profile_idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw_sample["row_idx"] = raw_sample["date_only"].map(profile_idx_by_date)

    selected_rows = []
    last_taken_idx = -np.inf
    for _, row in raw_sample.iterrows():
        if row["row_idx"] - last_taken_idx >= MIN_GAP:
            selected_rows.append(row)
            last_taken_idx = row["row_idx"]
    eff_sample = pd.DataFrame(selected_rows).reset_index(drop=True)
    print(f"Effective (non-overlapping, >= {MIN_GAP} trading days apart) independent bets: {len(eff_sample)} "
          f"({len(eff_sample) / len(raw_sample):.1%} of raw count)\n")

    print("=== Re-testing H_R's pre-registered decision rule under the effective (de-clustered) bet set ===")
    all_met = True
    for h, col in [(1, "fwd_ret_1d"), (5, "fwd_ret_5d")]:
        s = eff_sample.dropna(subset=[col])
        res = block_bootstrap_mean(s[col].tolist(), block_size=1, n_bootstrap=5000, seed=0)  # already non-overlapping
        significant = res.p_value < ALPHA and res.point_estimate > 0
        material = res.point_estimate > MATERIALITY_FLOOR
        condition_met = significant and material
        all_met = all_met and condition_met
        print(f"{h}-day arm (effective bets): n={len(s)}, mean={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}], significant={significant}, material={material}, "
              f"CONDITION MET={condition_met}")

    print(f"\nDECISION under effective bets: H_R {'SUPPORTED' if all_met else 'NOT SUPPORTED'}")

    print("\n=== Corrected annualized Sharpe / PSR inputs (for a corrected DSR estimate) ===")
    series_5d = eff_sample.dropna(subset=["fwd_ret_5d"])["fwd_ret_5d"].to_numpy()
    n_eff = len(series_5d)
    mean, std = series_5d.mean(), series_5d.std(ddof=1)
    sr_hat = mean / std
    years = 4.0
    bets_per_year_eff = n_eff / years
    sr_ann_eff = sr_hat * np.sqrt(bets_per_year_eff)
    print(f"Effective n={n_eff}, mean={mean:+.2f}, std={std:.2f}, SR/bet={sr_hat:.4f}, "
          f"bets/year={bets_per_year_eff:.1f}, SR_ann (effective) = {sr_ann_eff:.3f}")
    print(f"(original, uncorrected trial-43 log used n_bets=394, bets/year={394/4:.1f}, SR_ann=1.774 -- "
          f"compare directly)")


if __name__ == "__main__":
    main()
