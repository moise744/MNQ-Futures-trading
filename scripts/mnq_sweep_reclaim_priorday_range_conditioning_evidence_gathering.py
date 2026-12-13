"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.210+)
-- applying the newly-established "reference-level activity-regime"
filter pattern (v22.206-210's own consolidated methodological finding)
to generate a genuinely fresh test: does conditioning the already-NULL
liquidity-sweep-failure-reclaim candidate (v21.3, prior-day high/low
level) on the PRIOR DAY's own RTH range -- the very period that FORMS
the reference level itself -- reveal a discrimination the unconditioned
pooled test missed? This mirrors exactly the structural property both
successful filters shared (v22.206 MNQ_CAA1/overnight-range,
v22.208 XAUUSD_ARLB1/Asian-range): the conditioning variable is the
activity regime of the period that forms or immediately precedes the
candidate's own reference level.

Not a rescue of v21.3's own closed NULL result in the sense of tuning
parameters until significance appears (Part I Sec 12) -- this applies a
specific, independently-motivated, freshly-discovered structural
principle (not previously available when v21.3 was tested) to a
genuinely new conditioning dimension never tried on this candidate.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness, mirroring the successful filters' own framing: NARROW
-PRIOR-DAY-RANGE account -- a day with an unusually tight RTH range
forms a cleaner, more decisively-defended high/low level (fewer
genuine tests, less "noise" already priced into it), making a
subsequent sweep-and-reclaim of that level MORE informative/reliable.
WIDE-PRIOR-DAY-RANGE account (equally plausible) -- a wide prior day
suggests the level was already tested repeatedly intraday, thinning
out genuine resting liquidity by the time it is swept again the next
day, weakening the signal.

Construction: reuses the identical sweep/reclaim event population from
v21.3 verbatim (`find_sweeps`, `find_reclaims`). Prior RTH day's own
range (high-low) causally normalized by a trailing 20-day average,
terciled; events split accordingly; forward return signed onto the
fade direction (matching v21.3's own established convention).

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

from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    find_reclaims,
    find_sweeps,
    to_rth,
)
from engine.corpus import load_continuous_front_month

ADR_WINDOW = 20
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_prior_day_range_ratio(rth: pd.DataFrame) -> pd.Series:
    rth = rth.copy()
    daily_range = rth.groupby("trade_date").apply(lambda g: g["high"].max() - g["low"].min())
    daily_range.index = pd.to_datetime(daily_range.index)
    daily_range = daily_range.sort_index()
    avg20 = daily_range.shift(1).rolling(ADR_WINDOW).mean()
    return daily_range / avg20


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
        signed = sub_fwd * (-e["reclaim_dir"])
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "FADE CONFIRMED" if res.point_estimate > 0 else "FADE CONTRADICTED"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def run_block(rth_full: pd.DataFrame, range_ratio: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    marked = find_reclaims(find_sweeps(block))
    events = marked[marked["reclaim_dir"] != 0].copy()
    events["trade_date_ts"] = pd.to_datetime(events["trade_date"])
    events["range_ratio"] = events["trade_date_ts"].map(range_ratio)
    events = events.dropna(subset=["range_ratio"])

    threshold_lo = events["range_ratio"].quantile(1 / 3)
    threshold_hi = events["range_ratio"].quantile(2 / 3)
    narrow = events[events["range_ratio"] <= threshold_lo]
    wide = events[events["range_ratio"] >= threshold_hi]
    run_group(rth_full, narrow, "NARROW prior-day range")
    run_group(rth_full, wide, "WIDE prior-day range")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)

    print("Computing prior-day RTH range ratio...")
    range_ratio = build_prior_day_range_ratio(rth)

    run_block(rth, range_ratio, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, range_ratio, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Applying the newly-consolidated reference-level activity-regime filter pattern (v22.210) to")
    print("the already-NULL sweep-failure-reclaim candidate (v21.3) -- a genuinely new conditioning test.")


if __name__ == "__main__":
    main()
