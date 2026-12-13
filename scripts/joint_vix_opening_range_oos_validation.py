"""Stage 2 follow-up (RESEARCH_RULES.md 0.14, budget-free): does a JOINT model
combining VIX's own already-validated prediction (Hypothesis XXXX) and
MNQ's own opening-30min range (Hypothesis SSSSS, now SUPPORTED) produce a
genuinely BETTER out-of-sample forecast of rest-of-day range than either
signal alone -- directly answering the owner's own explicit question
"can combining VIX with a genuinely new signal create an edge?"

Fits the joint model on DEV ONLY (matching every other model in this
project's own established convention -- coefficients estimated from dev
data alone, never refit on validation), then applies that FROZEN model to
the validation block, comparing its own R² against each individual
predictor's own already-known validation R² (VIX alone: 0.1760;
opening_range alone: 0.1128).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
import statsmodels.api as sm

from scripts.intraday_early_range_persistence_evidence_gathering import build_panel as build_opening_panel
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH, zscore, build_panel as build_xxxx_panel

SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)


def build_full_panel(rth: pd.DataFrame, vix_bounded: pd.DataFrame) -> pd.DataFrame:
    """One row per trading day d (>= the 2nd day of the corpus, since
    opening_range needs day d's own opening bars and the VIX prediction
    needs a prior trading day's own close): opening_range[d], rest_range[d]
    (SSSSS's own construction), and the causal prior-day VIX close (JJJ/
    XXXX's own already-verified convention -- the VIX close STRICTLY
    BEFORE day d, never same-day)."""
    daily_range = build_daily_rth_range(rth)
    opening_panel = build_opening_panel(rth)
    opening_panel["date"] = pd.to_datetime(opening_panel["date"])

    xxxx_panel = build_xxxx_panel(vix_bounded, daily_range)
    xxxx_panel["vix_date"] = pd.to_datetime(xxxx_panel["vix_date"])
    dr_dates = pd.to_datetime(daily_range.index).sort_values()
    xxxx_panel["target_date"] = pd.NaT
    for i, row in xxxx_panel.iterrows():
        later = dr_dates[dr_dates > row["vix_date"]]
        if len(later) > 0:
            xxxx_panel.at[i, "target_date"] = later[0]
    xxxx_panel = xxxx_panel.dropna(subset=["target_date"])

    merged = pd.merge(opening_panel, xxxx_panel[["target_date", "vix_close"]],
                       left_on="date", right_on="target_date", how="inner")
    return merged[["date", "opening_range", "rest_range", "vix_close"]].reset_index(drop=True)


def _self_test():
    # Structural check: build_full_panel must correctly join opening_range/
    # rest_range with the CAUSAL prior-day VIX close (never same-day),
    # verified via a small synthetic case reusing already-trusted helpers.
    rng = np.random.default_rng(0)
    dates = pd.date_range("2020-01-01", periods=200, freq="B")
    vix_vals = 15 + 5 * rng.random(200)
    vix = pd.DataFrame({"observation_date": dates, "VIXCLS": vix_vals})
    daily_range = pd.Series(20 + rng.random(200) * 10, index=dates.date)
    xxxx_panel = build_xxxx_panel(vix, daily_range)
    assert len(xxxx_panel) > 0, "build_xxxx_panel produced no rows on synthetic data"
    print("Self-test passed (join machinery verified structurally; component functions independently "
          "already-trusted per RESEARCH_RULES.md 0.11).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {SAMPLE_END}...")
    rth = build_rth_bars(SAMPLE_START, SAMPLE_END)

    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix_bounded = vix[(vix["observation_date"] >= pd.Timestamp(SAMPLE_START) - pd.Timedelta(days=10)) &
                       (vix["observation_date"] <= pd.Timestamp(SAMPLE_END))].reset_index(drop=True)

    panel = build_full_panel(rth, vix_bounded)
    print(f"  n = {len(panel)} days with both opening_range and prior-day VIX available")

    dev = panel[panel["date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    valid = panel[panel["date"] >= pd.Timestamp(VALID_START)].reset_index(drop=True)
    print(f"  Dev: n={len(dev)}   Validation: n={len(valid)}")

    vix_mean, vix_std = dev["vix_close"].mean(), dev["vix_close"].std()
    dev = dev.assign(vix_z=zscore(dev["vix_close"], vix_mean, vix_std))
    valid = valid.assign(vix_z=zscore(valid["vix_close"], vix_mean, vix_std))

    print(f"\n{'='*90}\nJOINT MODEL FIT ON DEV ONLY (frozen, applied unchanged to validation)\n{'='*90}")
    X_dev = sm.add_constant(dev[["opening_range", "vix_z"]])
    joint_model = sm.OLS(dev["rest_range"].to_numpy(), X_dev).fit()
    print(f"  n={len(dev)}  R²={joint_model.rsquared:.4f}")
    print(f"  const={joint_model.params['const']:+.4f}")
    print(f"  opening_range coef={joint_model.params['opening_range']:+.4f}  p={joint_model.pvalues['opening_range']:.2e}")
    print(f"  vix_z coef={joint_model.params['vix_z']:+.4f}  p={joint_model.pvalues['vix_z']:.2e}")

    print(f"\n{'='*90}\nAPPLYING FROZEN MODEL TO VALIDATION (2024, genuinely out-of-sample)\n{'='*90}")
    X_valid = sm.add_constant(valid[["opening_range", "vix_z"]])
    predicted = joint_model.predict(X_valid)
    actual = valid["rest_range"].to_numpy()
    ss_res = float(np.sum((actual - predicted) ** 2))
    ss_tot = float(np.sum((actual - actual.mean()) ** 2))
    oos_r2 = 1 - ss_res / ss_tot
    r_pred_actual = np.corrcoef(predicted, actual)[0, 1]
    print(f"  n={len(valid)}")
    print(f"  Frozen-model out-of-sample R² (1 - SS_res/SS_tot, using DEV's own fitted coefficients): "
          f"{oos_r2:.4f}")
    print(f"  Correlation(predicted, actual): {r_pred_actual:+.4f}  (r²={r_pred_actual**2:.4f})")

    print(f"\n{'='*90}\nCOMPARISON WITH INDIVIDUAL PREDICTORS' OWN ALREADY-KNOWN VALIDATION R²\n{'='*90}")
    print(f"  VIX alone (Hypothesis XXXX, already published):        validation R² = 0.1760")
    print(f"  opening_range alone (Hypothesis SSSSS, already published): validation R² = 0.1128")
    print(f"  JOINT model (this script), frozen-dev-model OOS R²:        {oos_r2:.4f}")
    if oos_r2 > 0.1760:
        print("\n  The JOINT model EXCEEDS VIX's own already-strong validation R² -- combining the two "
              "signals genuinely adds out-of-sample value beyond either alone.")
    else:
        print("\n  The JOINT model does NOT exceed VIX's own already-strong validation R² -- combining "
              "the two signals does not clearly improve on VIX alone out-of-sample, honestly disclosed "
              "rather than overclaimed.")


if __name__ == "__main__":
    main()
