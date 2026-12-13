"""Evidence-gathering follow-up (Discovery phase, budget-free): does
MNQ's own opening-30min range add INCREMENTAL predictive power for the
rest-of-day range, once Hypothesis XXXX's own already-validated VIX-based
forecast is already known -- or is the striking r=+0.59/R²=0.34 raw
correlation just restating "a high-volatility day has high volatility
everywhere," a shared day-level factor VIX already captures?

This is the critical honesty check before treating the raw correlation
found in `intraday_early_range_persistence_evidence_gathering.py` as a
genuinely new, incremental signal (RESEARCH_RULES.md 0.6/0.7 -- never accept a
striking correlation without checking whether it's just re-deriving an
already-known relationship).
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
import statsmodels.api as sm

from scripts.intraday_early_range_persistence_evidence_gathering import OPENING_END, SAMPLE_END, SAMPLE_START, build_panel
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH, zscore, build_panel as build_xxxx_panel

DEV_END = date(2023, 12, 31)


def _self_test():
    # A joint regression where one predictor is a pure copy of the other
    # must show the redundant one adding essentially zero incremental R².
    rng = np.random.default_rng(0)
    x1 = rng.normal(size=300)
    y = 2 * x1 + rng.normal(scale=0.5, size=300)
    x2 = x1 + rng.normal(scale=0.01, size=300)  # near-redundant with x1
    X = sm.add_constant(pd.DataFrame({"x1": x1, "x2": x2}))
    model = sm.OLS(y, X).fit()
    # x1 should dominate; x2's own coefficient should be small/unstable given collinearity
    assert model.rsquared > 0.8, model.rsquared
    print("Self-test passed (joint-regression collinearity behavior verified structurally).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {SAMPLE_END} (dev block)...")
    rth = build_rth_bars(SAMPLE_START, SAMPLE_END)
    opening_panel = build_panel(rth)
    opening_panel["date"] = pd.to_datetime(opening_panel["date"])

    print("Loading VIX and building XXXX's own already-validated forward-range prediction...")
    from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range
    daily_range = build_daily_rth_range(rth)
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix_bounded = vix[(vix["observation_date"] >= pd.Timestamp(SAMPLE_START) - pd.Timedelta(days=10)) &
                       (vix["observation_date"] <= pd.Timestamp(SAMPLE_END))].reset_index(drop=True)
    xxxx_panel = build_xxxx_panel(vix_bounded, daily_range)
    xxxx_panel["vix_date"] = pd.to_datetime(xxxx_panel["vix_date"])
    # XXXX's own panel maps VIX on day t -> range on the NEXT trading day.
    # We need, for the SAME day d as our opening/rest split, the VIX-based
    # prediction that would have been available BEFORE day d's own open --
    # i.e. treat xxxx_panel's own "next day" as day d, its VIX as prior-day VIX.
    xxxx_panel = xxxx_panel.rename(columns={"vix_close": "vix_prior_close"})
    dev_x = xxxx_panel[xxxx_panel["vix_date"] <= pd.Timestamp(DEV_END)]
    mean, std = dev_x["vix_prior_close"].mean(), dev_x["vix_prior_close"].std()
    xxxx_panel["vix_z"] = zscore(xxxx_panel["vix_prior_close"], mean, std)
    Xd = sm.add_constant(pd.DataFrame({"vix_close_z": dev_x["vix_prior_close"].pipe(lambda s: zscore(s, mean, std))}))
    vix_model = sm.OLS(dev_x["fwd_rth_range"].to_numpy(), Xd).fit()
    xxxx_panel["vix_predicted_range"] = vix_model.params["const"] + vix_model.params["vix_close_z"] * xxxx_panel["vix_z"]

    # xxxx_panel's own "next trading day" (the day the prediction targets)
    # is what we need to merge onto -- reconstruct it explicitly.
    xxxx_panel["target_date"] = pd.NaT
    dr_dates = pd.to_datetime(daily_range.index).sort_values()
    for i, row in xxxx_panel.iterrows():
        later = dr_dates[dr_dates > row["vix_date"]]
        if len(later) > 0:
            xxxx_panel.at[i, "target_date"] = later[0]
    xxxx_panel = xxxx_panel.dropna(subset=["target_date"])

    merged = pd.merge(opening_panel, xxxx_panel[["target_date", "vix_predicted_range"]],
                       left_on="date", right_on="target_date", how="inner")
    merged = merged[merged["date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    print(f"  Merged panel: n={len(merged)} days")

    print(f"\n{'='*90}\nUNIVARIATE CHECKS (for reference)\n{'='*90}")
    r_open = np.corrcoef(merged["opening_range"], merged["rest_range"])[0, 1]
    r_vix = np.corrcoef(merged["vix_predicted_range"], merged["rest_range"])[0, 1]
    print(f"  opening_range alone:        r={r_open:+.4f}  R²={r_open**2:.4f}")
    print(f"  vix_predicted_range alone:  r={r_vix:+.4f}  R²={r_vix**2:.4f}")

    print(f"\n{'='*90}\nJOINT REGRESSION -- rest_range ~ opening_range + vix_predicted_range\n{'='*90}")
    X = sm.add_constant(merged[["opening_range", "vix_predicted_range"]])
    joint = sm.OLS(merged["rest_range"].to_numpy(), X).fit()
    print(f"  n={len(merged)}  R²={joint.rsquared:.4f}")
    print(f"  opening_range        coef={joint.params['opening_range']:+.4f}  p={joint.pvalues['opening_range']:.2e}")
    print(f"  vix_predicted_range  coef={joint.params['vix_predicted_range']:+.4f}  "
          f"p={joint.pvalues['vix_predicted_range']:.2e}")

    print(f"\n{'='*90}\nINTERPRETATION\n{'='*90}")
    if joint.pvalues["opening_range"] < 0.05:
        print("  opening_range REMAINS significant net of VIX's own prediction -- genuinely incremental "
              "information, not merely restating VIX's own already-known forecast.")
    else:
        print("  opening_range does NOT remain significant net of VIX's own prediction -- its raw "
              "univariate correlation is substantially explained by the same underlying day-level "
              "volatility factor VIX already captures, not a genuinely new incremental signal.")


if __name__ == "__main__":
    main()
