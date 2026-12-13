"""Phase 5 -- Hypothesis II: Cross-Asset Correlation Regime Conditions MNQ
Momentum, Extended (5-asset basket) -- self-directed robustness check,
extending Hypothesis DD's own 3-asset basket (SMH, N225, GDAXI) with two
more already-owned broad-market proxies (SPY, QQQE), applying the same
"does a promising near-miss survive a natural, pre-registered broadening"
logic the owner's own GG->HH direction just validated as valuable.

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_II_PREREGISTRATION.md` -- the extended basket
was frozen before this script was ever run.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase8_hypothesis_s_full_correction_retest import build_fully_corrected_profile

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
CORR_WINDOW = 20
MOM_HORIZON = 5


def load_daily_close(path: str, col: str) -> pd.Series:
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"].astype(str).str.split(" ").str[0])
    return df.set_index("date")[col].sort_index()


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023 (corrected construction)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    profile = build_fully_corrected_profile(minute)
    mnq_close = profile.set_index("date_only")["close"]
    mnq_close.index = pd.to_datetime(mnq_close.index)

    smh = load_daily_close("data/smh/smh_daily_2020_2023.csv", "smh_close")
    n225 = load_daily_close("data/intl_indices/n225_daily_2020_2023.csv", "n225_close")
    gdaxi = load_daily_close("data/intl_indices/gdaxi_daily_2020_2023.csv", "gdaxi_close")
    spy = load_daily_close("data/spy/spy_daily_2020_2023.csv", "spy_close")
    qqqe = load_daily_close("data/qqqe/qqqe_daily_2020_2023.csv", "qqqe_close")

    df = pd.DataFrame({"mnq": mnq_close}).join([
        smh.rename("smh"), n225.rename("n225"), gdaxi.rename("gdaxi"),
        spy.rename("spy"), qqqe.rename("qqqe"),
    ], how="inner").sort_index()
    print(f"Joined daily rows (MNQ + SMH + N225 + GDAXI + SPY + QQQE, inner join on date): {len(df)}")

    rets = df.pct_change()
    basket_ret = rets[["smh", "n225", "gdaxi", "spy", "qqqe"]].mean(axis=1)
    mnq_ret = rets["mnq"]

    reg = mnq_ret.rolling(CORR_WINDOW).corr(basket_ret)
    mom = np.sign(df["mnq"].pct_change(MOM_HORIZON))
    fwd_pts = df["mnq"].shift(-MOM_HORIZON) - df["mnq"]

    work = pd.DataFrame({"reg": reg, "mom": mom, "fwd_pts": fwd_pts}).dropna()
    print(f"Rows with valid reg/mom/fwd: {len(work)}")

    work = work.reset_index(drop=True)
    sampled = work.iloc[::MOM_HORIZON].copy()
    print(f"Non-overlapping (every {MOM_HORIZON}th day) sample: {len(sampled)}")

    sampled["aligned"] = sampled["mom"] * sampled["fwd_pts"]
    median_reg = sampled["reg"].median()
    print(f"Median 20-day correlation (regime split threshold): {median_reg:+.4f}")

    high = sampled[sampled["reg"] > median_reg]
    low = sampled[sampled["reg"] <= median_reg]

    res_high = block_bootstrap_mean(high["aligned"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res_high.p_value < ALPHA and res_high.point_estimate > 0
    material = res_high.point_estimate > MATERIALITY_FLOOR
    supported = significant and material

    print("\n" + "=" * 78)
    print("PRIMARY TEST: HIGH correlation-regime subset (reg > median), 5-ASSET BASKET")
    print("=" * 78)
    print(f"n={len(high)}, mean(aligned)={res_high.point_estimate:+.2f} pts, p={res_high.p_value:.4f}, "
          f"CI=[{res_high.ci_low:+.2f},{res_high.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_II {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    res_low = block_bootstrap_mean(low["aligned"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print("\n" + "=" * 78)
    print("DESCRIPTIVE CONTRAST: LOW correlation-regime subset -- not itself a decision gate")
    print("=" * 78)
    print(f"n={len(low)}, mean(aligned)={res_low.point_estimate:+.2f} pts, p={res_low.p_value:.4f}, "
          f"CI=[{res_low.ci_low:+.2f},{res_low.ci_high:+.2f}]")

    print("\n=== Comparison to DD (3-asset basket) ===")
    print(f"{'':<30}{'n':>6}{'high mean':>12}{'high p':>10}{'low mean':>12}{'low p':>10}")
    print(f"{'DD (SMH/N225/GDAXI)':<30}{73:>6}{77.14:>12.2f}{0.2024:>10.4f}{-42.28:>12.2f}{0.4424:>10.4f}")
    print(f"{'II (+SPY/QQQE)':<30}{len(high):>6}{res_high.point_estimate:>12.2f}{res_high.p_value:>10.4f}"
          f"{res_low.point_estimate:>12.2f}{res_low.p_value:>10.4f}")

    trial = log_trial(
        hypothesis_id="H_II_correlation_regime_momentum_extended",
        description="Cross-asset (SMH/N225/GDAXI/SPY/QQQE equal-weight, 5-asset basket) 20-day rolling "
                    "correlation with MNQ conditions whether MNQ's own 5-day momentum continues; extends "
                    "H_DD's own 3-asset basket per the owner's GG->HH robustness-check direction",
        parameters={"corr_window": CORR_WINDOW, "momentum_horizon": MOM_HORIZON,
                    "materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA, "regime_split": "median",
                    "basket": ["SMH", "N225", "GDAXI", "SPY", "QQQE"]},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(high),
        sharpe_ratio=None,
        return_series=high["aligned"].tolist(),
        return_series_horizon="5d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
