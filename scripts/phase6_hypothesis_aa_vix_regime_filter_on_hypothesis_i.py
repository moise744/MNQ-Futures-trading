"""FX & XAU/USD track, Stage 2 (Strategy Engineering) -- connecting
Hypothesis AA (VIX predicts broad dollar strength) to Hypothesis I's own
already-built execution infrastructure (the OCO straddle + stop-loss,
Variant C): does conditioning Variant C's own trades on the VIX regime
prevailing at each FOMC meeting show any descriptive pattern?

Motivation, per AA's own remaining honest path named in
FXGOLD_PHASE6_HYPOTHESIS_AA_STAGE2_TRANSLATION.md: "use the VIX->broad-
dollar relationship as a regime/context filter for another pair's own
future signal/entry work, rather than as its own standalone tradable
construction." This is the first concrete attempt at that idea -- testing
whether Hypothesis I's own magnitude edge (SEP meetings move more when
markets are already stressed) shows a cleaner signature specifically
during elevated-VIX meetings.

IMPORTANT, DISCLOSED LIMITATION: this track's own one-shot 2025-present
holdout was already permanently spent (on Variant C itself, unconditioned
-- FXGOLD_PHASE7_HYPOTHESIS_I_OCO_STRADDLE_EXECUTION.md Section 10). This
analysis therefore has NO further out-of-sample data available to
validate any pattern found here -- it is explicitly DESCRIPTIVE /
EXPLORATORY on the already-examined 2008-2024 sample, not a fresh
hypothesis test, and CANNOT be formally validated the way this project's
own standard two-gate discipline would normally require. Any pattern
found here is a lead for future data (once more FOMC meetings accumulate
beyond the current corpus), not a claim of a validated effect.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from phase7_hypothesis_i_oco_straddle_with_stop import (
    DEV_END, DEV_START, EXT_END, EXT_START, VAL_END, VAL_START, run_block,
)

PAIRS = ["usdjpy", "eurusd", "gbpusd"]
VIX_PATH = "data/external_macro/fred_vixcls.csv"


def load_vix() -> pd.DataFrame:
    vix = pd.read_csv(VIX_PATH)
    vix["date_only"] = pd.to_datetime(vix["observation_date"])
    vix["VIXCLS"] = pd.to_numeric(vix["VIXCLS"], errors="coerce")
    return vix.dropna(subset=["VIXCLS"]).sort_values("date_only").reset_index(drop=True)


def main():
    all_traded = []
    for pair in PAIRS:
        import phase7_hypothesis_i_oco_straddle_with_stop as mod
        mod.SYMBOL = pair
        dev = run_block(DEV_START, DEV_END, f"{pair.upper()} Development")
        val = run_block(VAL_START, VAL_END, f"{pair.upper()} Validation")
        ext = run_block(EXT_START, EXT_END, f"{pair.upper()} Extension")
        combined = pd.concat([dev, val, ext], ignore_index=True)
        combined["pair"] = pair
        all_traded.append(combined)

    pooled = pd.concat(all_traded, ignore_index=True).sort_values("meeting_date").reset_index(drop=True)

    vix = load_vix()
    # For each meeting date, find the most recent VIX close strictly before the meeting (pre-meeting VIX level).
    vix_levels = []
    for meeting_date in pooled["meeting_date"]:
        prior = vix[vix["date_only"] < meeting_date]
        vix_levels.append(prior["VIXCLS"].iloc[-1] if len(prior) > 0 else np.nan)
    pooled["pre_meeting_vix"] = vix_levels
    pooled = pooled.dropna(subset=["pre_meeting_vix"])

    median_vix = pooled["pre_meeting_vix"].median()
    print(f"Pooled trades: n={len(pooled)}, pre-meeting VIX median={median_vix:.2f} "
          f"(range {pooled['pre_meeting_vix'].min():.2f}-{pooled['pre_meeting_vix'].max():.2f})")

    high_vix = pooled[pooled["pre_meeting_vix"] >= median_vix]
    low_vix = pooled[pooled["pre_meeting_vix"] < median_vix]

    print("\n" + "=" * 78)
    print("DESCRIPTIVE SPLIT: Variant C net returns by pre-meeting VIX regime (median split)")
    print("=" * 78)
    for label, sub in [("HIGH VIX (>= median)", high_vix), ("LOW VIX (< median)", low_vix)]:
        mean_ret = sub["net_ret"].mean()
        win_rate = (sub["net_ret"] > 0).mean()
        res = block_bootstrap_mean(sub["net_ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
        print(f"\n{label}: n={len(sub)}, mean={mean_ret:+.5f} ({mean_ret*100:+.3f}%), win_rate={win_rate:.1%}")
        print(f"  block_bootstrap_mean: p={res.p_value:.4f}, CI=[{res.ci_low:+.5f},{res.ci_high:+.5f}]")

    print("\n" + "=" * 78)
    print("COMPARISON")
    print("=" * 78)
    print(f"  Full pooled (unconditioned, already reported): mean=+0.00145 (+0.145%), p=0.0616")
    print(f"  High-VIX subset:  mean={high_vix['net_ret'].mean():+.5f}")
    print(f"  Low-VIX subset:   mean={low_vix['net_ret'].mean():+.5f}")
    print("\n  ** DESCRIPTIVE ONLY -- no out-of-sample data remains to validate this split (holdout spent). **")


if __name__ == "__main__":
    main()
