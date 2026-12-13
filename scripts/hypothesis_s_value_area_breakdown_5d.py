"""Phase 5 -- Hypothesis S: Market Profile Value Area Breakdown Rejection, 5-day horizon only.

Formal, pre-registered trial per `reports/PHASE5_HYPOTHESIS_S_PREREGISTRATION.md`.
Narrows Hypothesis R (closed NOT SUPPORTED) to the single component that
survived R's own bet-independence correction, with correct (non-overlapping)
bet-counting built in from the start rather than discovered post-hoc.

Decision rule (pre-registered, single condition):
  Effective-bet mean 5-day return significant (block-bootstrap, alpha=0.05,
  positive) AND exceeds the 2.0-point materiality floor.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
MIN_GAP = 5


def main():
    print("=== Phase 5 -- Hypothesis S: formal pre-registered trial ===")
    print(f"Bucket size={BUCKET_SIZE}, Value Area={VALUE_AREA_PCT:.0%}, materiality floor={MATERIALITY_FLOOR} pts, "
          f"alpha={ALPHA}, min bet gap={MIN_GAP} trading days\n")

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
    eff_sample = pd.DataFrame(selected_rows).reset_index(drop=True)
    print(f"Raw breakout_down occurrences: {len(raw_sample)}; effective non-overlapping bets: {len(eff_sample)}\n")

    s = eff_sample.dropna(subset=["fwd_ret_5d"])
    res = block_bootstrap_mean(s["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA and res.point_estimate > 0
    material = res.point_estimate > MATERIALITY_FLOOR
    supported = significant and material

    print(f"5-day arm (effective bets): n={len(s)}, mean={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"\n=== DECISION: H_S {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===\n")

    print("=== Regime breakdown (descriptive, not part of decision rule) ===")
    s2 = s.copy()
    s2["year"] = pd.to_datetime(s2["date_only"]).dt.year
    for yr in sorted(s2["year"].unique()):
        sy = s2[s2["year"] == yr]
        if len(sy) < 8:
            continue
        res_y = block_bootstrap_mean(sy["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(sy)}, mean={res_y.point_estimate:+.2f}, p={res_y.p_value:.4f}")
    ex2020 = s2[s2["year"] != 2020]
    res_ex = block_bootstrap_mean(ex2020["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"  ex-2020: n={len(ex2020)}, mean={res_ex.point_estimate:+.2f}, p={res_ex.p_value:.4f}")

    trial = log_trial(
        hypothesis_id="H_S_value_area_breakdown_5d_only",
        description="Phase 5 Hypothesis S: Market Profile Value Area breakdown rejection, 5-day horizon "
                    "only, effective (non-overlapping) bet count built in from the start, correcting H_R's "
                    "post-hoc-discovered bet-independence flaw",
        parameters={"bucket_size": BUCKET_SIZE, "value_area_pct": VALUE_AREA_PCT, "materiality_floor": MATERIALITY_FLOOR,
                    "alpha": ALPHA, "min_gap_trading_days": MIN_GAP, "horizon": "5d"},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(s),
        sharpe_ratio=None,
        return_series=s["fwd_ret_5d"].tolist(),
        return_series_horizon="5d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
