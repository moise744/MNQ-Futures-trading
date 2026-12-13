"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.205+)
-- a genuinely NEW conditioning attempt on MNQ_CAA1 (continuation-after
-absorption, formally registered Trial #1), using the overnight-range
magnitude classifier (v22.185, PROMISING/EXPLORATORY) -- a variable that
did not exist during MNQ_CAA1's own original five conditioning attempts
(v22.19 clustering-ratio level, v22.20 acceleration, v22.21 GEX regime),
so this is not a re-run of already-closed work, genuinely new ground.

Not a rescue attempt (Part I Sec 12) -- MNQ_CAA1 remains PROMISING/
EXPLORATORY on its own already-established record regardless of this
result; this asks whether the candidate's own edge concentrates in a
particular overnight-volatility regime, a legitimate portfolio/
robustness question, not a re-test of statistical existence.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: HIGH-OVERNIGHT-RANGE account -- a day following an
unusually active overnight session may see genuinely different RTH
absorption dynamics (more real participation, sharper resolution),
plausibly strengthening or weakening the continuation-after-absorption
edge. LOW-OVERNIGHT-RANGE account -- a quiet overnight session could
instead precede calmer, more orderly RTH absorption events, favoring
the OPPOSITE regime. No direction assumed in advance.

Construction: reuses MNQ_CAA1's own identical, frozen event population
(`find_absorption_tests`) verbatim; conditions on the overnight-range
ratio (v22.185's own construction) for the ABSORPTION EVENT's own
trading day; events split into within-block overnight-range terciles.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_absorption_near_objective_level_evidence_gathering import HIGH_VOLUME_TERCILE, compute_vol_ratio, find_absorption_tests
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import build_prior_day_levels, to_rth
from mnq_overnight_range_rth_volatility_evidence_gathering import ADR_WINDOW, build_daily_overnight_range

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_group(rth_full: pd.DataFrame, events: pd.DataFrame, group_name: str):
    print(f"\n  {group_name}: n={len(events):,}")
    if len(events) < 30:
        print("    too few events, skipping")
        return
    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["test_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION confirmed" if res.point_estimate > 0 else "FADE"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def run_block(rth_full: pd.DataFrame, orange_ratio: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    raw_block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    block = find_absorption_tests(raw_block, vol_thresh)
    events = block[block["test_dir"] != 0].copy()
    events["trade_date"] = pd.to_datetime(events.index.date)
    events["orange_ratio"] = events["trade_date"].map(orange_ratio)
    events = events.dropna(subset=["orange_ratio"])

    threshold_lo = events["orange_ratio"].quantile(1 / 3)
    threshold_hi = events["orange_ratio"].quantile(2 / 3)
    high = events[events["orange_ratio"] >= threshold_hi]
    low = events[events["orange_ratio"] <= threshold_lo]
    run_group(rth_full, high, "HIGH overnight-range day")
    run_group(rth_full, low, "LOW overnight-range day")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    print("Computing overnight-range ratio (v22.185's own construction)...")
    orange = build_daily_overnight_range(full, rth)
    orange["orange_avg20"] = orange["overnight_range"].shift(1).rolling(ADR_WINDOW).mean()
    orange_ratio = (orange["overnight_range"] / orange["orange_avg20"])

    run_block(rth, orange_ratio, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, orange_ratio, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("A genuinely new conditioning of MNQ_CAA1 using the overnight-range classifier (v22.185),")
    print("which did not exist during the original 5 conditioning attempts.")


if __name__ == "__main__":
    main()
