"""Out-of-sample replication of Hypothesis S on the 2024 validation block.

NOT touching the 2025 one-shot holdout -- that remains reserved for a
frozen, assembled strategy per RESEARCH_RULES.md 0.8, and H_S is a single Phase 5-7
hypothesis, not an assembled strategy (Phase 9 has not happened). The 2024
block is explicitly designated for exactly this purpose ("2024 as an
out-of-sample validation block used for policy/parameter selection",
RESEARCH_RULES.md 0.8) -- direct precedent exists in this project's own history
(Hypothesis N's trial 39, fold_or_split="2024 validation block").

This directly addresses H_S's own stated limitation ("same 2020-2023
development block the mechanism was discovered on... 2024 validation block
... remain untouched") -- applies H_S's EXACT frozen construction (bucket
size, Value Area %, non-overlapping bet clustering, decision rule) to 2024
data, unchanged. No parameter is re-tuned here; changing anything after
seeing 2024's result would violate RESEARCH_RULES.md 0.7's pre-registration
discipline just as surely as if this were a fresh trial.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MIN_GAP = 5
MATERIALITY_FLOOR = 2.0
ALPHA = 0.05


def run_on_block(start: date, end: date, label: str):
    minute = load_continuous_front_month(start=start, end=end)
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
    profile["fwd_ret_5d"] = np.r_[closes[5:] - closes[:-5], [np.nan] * 5]

    raw_sample = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    profile_idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw_sample["row_idx"] = raw_sample["date_only"].map(profile_idx_by_date)

    selected_rows = []
    last_taken_idx = -np.inf
    for _, row in raw_sample.iterrows():
        if row["row_idx"] - last_taken_idx >= MIN_GAP:
            selected_rows.append(row)
            last_taken_idx = row["row_idx"]
    eff_sample = pd.DataFrame(selected_rows).reset_index(drop=True).dropna(subset=["fwd_ret_5d"])

    print(f"=== {label} ===")
    print(f"Raw breakout_down occurrences: {len(raw_sample)}; effective non-overlapping bets: {len(eff_sample)}")
    if len(eff_sample) < 5:
        print("Too few effective bets to test meaningfully.\n")
        return None

    res = block_bootstrap_mean(eff_sample["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA and res.point_estimate > 0
    material = res.point_estimate > MATERIALITY_FLOOR
    supported = significant and material
    print(f"n={len(eff_sample)}, mean={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}, REPLICATES={supported}\n")
    return eff_sample, res, supported


def main():
    print("Replicating Hypothesis S's exact frozen construction on 2024 (out-of-sample validation block, "
          "not the 2020-2023 development block it was discovered/tested on)\n")
    result = run_on_block(date(2024, 1, 1), date(2024, 12, 31), "2024 validation block")

    if result is not None:
        eff_sample, res, supported = result
        trial = log_trial(
            hypothesis_id="H_S_2024_validation_replication",
            description="Out-of-sample replication of Hypothesis S (Market Profile Value Area breakdown "
                        "rejection, 5d, effective non-overlapping bets) on the 2024 validation block, "
                        "exact frozen construction, no parameters changed after seeing 2020-2023 results",
            parameters={"bucket_size": BUCKET_SIZE, "value_area_pct": VALUE_AREA_PCT, "min_gap_trading_days": MIN_GAP,
                        "materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA},
            fold_or_split="2024 validation block",
            phase="5",
            n_bets=len(eff_sample),
            sharpe_ratio=None,
            return_series=eff_sample["fwd_ret_5d"].tolist(),
            return_series_horizon="5d",
        )
        print(f"Logged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
