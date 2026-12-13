"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.211+)
-- applying the "reference-level activity-regime" filter pattern
(v22.206-210) to a genuinely fresh level and timescale: the already
-tested round-number barrier crossing (v19.25/v22.24, MARGINAL), never
before conditioned on the LOCAL price-activity regime immediately
preceding the test. Unlike the two successful applications (which used
a session-level regime -- overnight range, Asian range -- for level
-based candidates that only fire once or twice per day), this tests the
same structural principle at MUCH finer, intrabar-adjacent granularity,
since round-number crossings fire far more frequently.

Not a rescue of a NULL result -- v19.25/v22.24's own round-number
screen is MARGINAL, not NULL, and this is a genuinely new conditioning
dimension.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: NARROW-LOCAL-RANGE account -- a round-number level
approached during an unusually quiet, tight local range (the preceding
30 minutes) reflects a cleaner, lower-noise test, plausibly making the
eventual break more informative. WIDE-LOCAL-RANGE account (equally
plausible) -- a round number approached amid already-elevated local
volatility could instead reflect a level being actively fought over,
with a break reflecting a more decisive resolution of that fight.

Construction: reuses the identical round-number crossing definition
from v19.25 verbatim (`build_signal`). Local range = high-low over the
preceding 30 one-minute bars (a fine, intrabar-scale window, distinct
from the daily/session-scale windows used in the two successful
filters), causally normalized by a trailing 20-day average of that same
30-bar range statistic; events split into within-block terciles.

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
from mnq_phaseB_round_number_barrier_evidence_gathering import ROUND_INCREMENT, build_signal, to_rth

LOCAL_WINDOW = 30
ADR_WINDOW_DAYS = 20
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_local_range_ratio(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["trade_date"] = df.index.date
    local_range = (df["high"].rolling(LOCAL_WINDOW).max() - df["low"].rolling(LOCAL_WINDOW).min()).shift(1)
    # causal trailing-20-day average of the SAME 30-bar range statistic, resampled to daily granularity
    daily_local_range_avg = local_range.groupby(df["trade_date"]).mean()
    daily_local_range_avg.index = pd.to_datetime(daily_local_range_avg.index)
    trailing_avg20 = daily_local_range_avg.rolling(ADR_WINDOW_DAYS, min_periods=ADR_WINDOW_DAYS).mean().shift(1)
    df["local_range_avg20"] = pd.to_datetime(df["trade_date"]).map(trailing_avg20)
    df["local_range_ratio"] = local_range / df["local_range_avg20"]
    return df


def run_group(df: pd.DataFrame, events: pd.DataFrame, group_name: str):
    print(f"\n  {group_name}: n={len(events):,}")
    if len(events) < 30:
        print("    too few events, skipping")
        return
    for h in FORWARD_HORIZONS_MIN:
        col = f"fwd_ret_signed_{h}m"
        sub = events.dropna(subset=[col])
        if len(sub) < 30:
            print(f"    horizon={h}m: too few obs, skipping")
            continue
        res = block_bootstrap_mean(sub[col].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REJECTION/FADE"
        print(f"    horizon={h}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = df[(df.index.date >= pd.Timestamp(start).date()) & (df.index.date <= pd.Timestamp(end).date())]
    events = block[(block["cross_dir"] != 0) & block["local_range_ratio"].notna()].copy()

    threshold_lo = events["local_range_ratio"].quantile(1 / 3)
    threshold_hi = events["local_range_ratio"].quantile(2 / 3)
    narrow = events[events["local_range_ratio"] <= threshold_lo]
    wide = events[events["local_range_ratio"] >= threshold_hi]
    run_group(block, narrow, "NARROW local range (calm approach)")
    run_group(block, wide, "WIDE local range (already volatile)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print(f"Detecting round-{ROUND_INCREMENT:.0f} crossings + local-range conditioning...")
    signal = build_signal(rth)
    signal = add_local_range_ratio(signal)

    run_block(signal, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(signal, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Applying the reference-level activity-regime filter pattern (v22.210) at intrabar-adjacent")
    print("granularity to the already-MARGINAL round-number crossing screen (v19.25/v22.24).")


if __name__ == "__main__":
    main()
