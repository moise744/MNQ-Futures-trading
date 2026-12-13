"""Phase 5 -- Hypothesis R: Market Profile Value Area Breakdown Rejection on MNQ.

Formal, pre-registered trial. Mechanism, signal definition, decision rule, and
regime-reporting plan are all fixed in advance in
`reports/PHASE5_HYPOTHESIS_R_PREREGISTRATION.md` -- this script implements that
specification exactly, reusing (not reimplementing) the Value Area construction
from the Discovery-stage script per RESEARCH_RULES.md 0.11.

Decision rule (pre-registered, both required jointly):
  1. 1-day arm: mean return significant (block-bootstrap, alpha=0.05, positive)
     AND exceeds the 2.0-point materiality floor.
  2. 5-day arm: same, block size 5.
A single-horizon-only significant result is NOT supported, per the
pre-registration's deliberately conservative structure (responsive to
Discovery's own horizon-inconsistent penetration-magnitude check).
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


def main():
    print("=== Phase 5 -- Hypothesis R: formal pre-registered trial ===")
    print(f"Bucket size={BUCKET_SIZE}, Value Area={VALUE_AREA_PCT:.0%}, materiality floor={MATERIALITY_FLOOR} pts, "
          f"alpha={ALPHA}\n")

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

    sample = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).copy()
    print(f"Sample: n={len(sample)} breakout_down days (2020-2023 development block)\n")

    results = {}
    for h, col in [(1, "fwd_ret_1d"), (5, "fwd_ret_5d")]:
        s = sample.dropna(subset=[col])
        res = block_bootstrap_mean(s[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        significant = res.p_value < ALPHA and res.point_estimate > 0
        material = res.point_estimate > MATERIALITY_FLOOR
        condition_met = significant and material
        results[h] = {
            "n": len(s), "mean": res.point_estimate, "p": res.p_value,
            "ci_low": res.ci_low, "ci_high": res.ci_high,
            "significant": significant, "material": material, "condition_met": condition_met,
            "return_series": s[col].tolist(),
        }
        print(f"{h}-day arm: n={len(s)}, mean={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
        print(f"  significant (p<{ALPHA}, positive)={significant}, material (>{MATERIALITY_FLOOR}pt)={material}, "
              f"CONDITION MET={condition_met}\n")

    h_r_supported = results[1]["condition_met"] and results[5]["condition_met"]
    print(f"=== DECISION: H_R {'SUPPORTED' if h_r_supported else 'NOT SUPPORTED'} ===")
    print("(both 1d and 5d conditions required jointly, per pre-registration)\n")

    print("=== Regime breakdown (pre-registered, descriptive) ===")
    for h, col in [(1, "fwd_ret_1d"), (5, "fwd_ret_5d")]:
        s = sample.dropna(subset=[col]).copy()
        s["year"] = pd.to_datetime(s["date_only"]).dt.year
        print(f"\n  -- {h}d arm by year --")
        for yr in sorted(s["year"].unique()):
            sy = s[s["year"] == yr]
            if len(sy) < 8:
                continue
            res_y = block_bootstrap_mean(sy[col].tolist(), block_size=h, n_bootstrap=2000, seed=0)
            print(f"  {yr}: n={len(sy)}, mean={res_y.point_estimate:+.2f}, p={res_y.p_value:.4f}")
        ex2020 = s[s["year"] != 2020]
        res_ex = block_bootstrap_mean(ex2020[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  ex-2020: n={len(ex2020)}, mean={res_ex.point_estimate:+.2f}, p={res_ex.p_value:.4f}")

    trial = log_trial(
        hypothesis_id="H_R_market_profile_value_area_breakdown",
        description="Phase 5 Hypothesis R: Market Profile Value Area breakdown rejection (breakout_down "
                    "classification, 1d+5d arms, joint decision rule)",
        parameters={"bucket_size": BUCKET_SIZE, "value_area_pct": VALUE_AREA_PCT, "materiality_floor": MATERIALITY_FLOOR,
                    "alpha": ALPHA, "horizons": {"1d": 1, "5d": 5}},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=results[1]["n"],
        sharpe_ratio=None,
        return_series=results[5]["return_series"],
        return_series_horizon="5d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
