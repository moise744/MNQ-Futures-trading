"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.387+)
-- Track B, continuing under the owner's own refined objective (v22.385):
primary output is CONDITIONAL DIRECTIONAL PROBABILITY, effect size, year
-by-year stability, and dev/validation OOS result -- NOT a trading
strategy. No thresholds/entries/stops/filters engineered.

A genuinely fresh combination, exploiting the already-disclosed modest
(~10% shared variance) redundancy between the two already-validated
overnight magnitude classifiers -- overnight RANGE (v22.185/382) and
overnight swing-point DENSITY (v22.372/381): a night can be wide with
FEW turning points (a genuine one-directional trend move) or wide with
MANY turning points (a wide but genuinely two-sided battle), and the
redundancy check already showed these are largely independent
dimensions. This tests whether the DISCREPANCY between them -- not
either measure alone -- carries directional information into RTH.

Mechanism, both tested with equal seriousness (Part II Sec II.6, name
the loser): TREND NIGHT (HIGH range + LOW density -- few turning points
covering a lot of ground, a genuine decisive directional move) predicted
to show CONTINUATION of the overnight session's own net direction into
RTH; CHOP NIGHT (LOW range + HIGH density -- many turning points
covering little net ground, genuine two-sided indecision) predicted to
show NO reliable tendency (a contrast case) -- direction not assumed in
advance for either quadrant.

Construction: reuses the already-verified overnight_range (v22.185) and
swing_density (v22.372) computations verbatim, merged by trade date.
TREND night = overnight_range in the top HALF of its own within-block
distribution AND swing_density in the bottom HALF of its own within
-block distribution (a genuine joint condition, not an arbitrary decile);
CHOP night = the mirror (bottom-half range, top-half density).
overnight_direction = sign of the overnight session's own net (open-to
-close) return; target = sign of the RTH open-to-close return. Primary
output: P(RTH direction matches overnight_direction) tested against a
null of 0.5 via block-bootstrap on the binary match indicator.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1 entirely untouched -- a genuinely NEW
base mechanism (a discrepancy signal), not a conditioning of an existing
candidate.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_range_rth_volatility_evidence_gathering import build_daily_overnight_range
from mnq_overnight_swing_count_rth_evidence_gathering import build_daily as build_swing_daily

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_panel(full: pd.DataFrame) -> pd.DataFrame:
    rth = to_rth(full)
    range_daily = build_daily_overnight_range(full, rth)
    swing_daily = build_swing_daily(full)

    range_daily.index = pd.to_datetime(range_daily.index).normalize()
    swing_daily.index = pd.to_datetime(swing_daily.index).normalize()

    daily = range_daily[["overnight_range"]].join(
        swing_daily[["swing_density", "overnight_ret", "rth_ret"]], how="inner"
    )
    daily = daily[(daily["overnight_ret"] != 0) & (daily["rth_ret"] != 0)]
    daily["match"] = (np.sign(daily["rth_ret"]) == np.sign(daily["overnight_ret"])).astype(int)
    return daily.dropna()


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    range_med = block["overnight_range"].median()
    density_med = block["swing_density"].median()

    trend = block[(block["overnight_range"] > range_med) & (block["swing_density"] <= density_med)]
    chop = block[(block["overnight_range"] <= range_med) & (block["swing_density"] > density_med)]
    print(f"  n total: {len(block):,}, TREND-night n={len(trend):,}, CHOP-night n={len(chop):,}")

    for name, sub in [("TREND night (HIGH range, LOW density)", trend), ("CHOP night (LOW range, HIGH density)", chop)]:
        if len(sub) < 15:
            print(f"  {name}: too few obs, skipping")
            continue
        res = block_bootstrap_mean(sub["match"].tolist(), block_size=5, n_bootstrap=3000, seed=0, null_value=0.5)
        signed_ret = (sub["rth_ret"] * np.sign(sub["overnight_ret"])).tolist()
        ret_res = block_bootstrap_mean(signed_ret, block_size=5, n_bootstrap=3000, seed=0, null_value=0.0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {name}: n={len(sub):,}")
        print(f"    P(continuation)={res.point_estimate:.3f} [CI {res.ci_low:.3f},{res.ci_high:.3f}], "
              f"p(vs 0.5)={res.p_value:.4f} [{sig}]")
        print(f"    mean signed RTH return={ret_res.point_estimate:+.6f}, p={ret_res.p_value:.4f}")


def run_year_check(daily: pd.DataFrame, years: list[int]):
    print(f"\n{'=' * 90}\nYear-by-year: TREND night's own P(continuation)\n{'=' * 90}")
    for year in years:
        sub_all = daily[(daily.index >= pd.Timestamp(f"{year}-01-01")) & (daily.index <= pd.Timestamp(f"{year}-12-31"))]
        if len(sub_all) < 30:
            print(f"  {year}: too few obs, skipping")
            continue
        range_med = sub_all["overnight_range"].median()
        density_med = sub_all["swing_density"].median()
        trend = sub_all[(sub_all["overnight_range"] > range_med) & (sub_all["swing_density"] <= density_med)]
        if len(trend) < 15:
            print(f"  {year}: too few TREND-night obs (n={len(trend)}), skipping")
            continue
        res = block_bootstrap_mean(trend["match"].tolist(), block_size=5, n_bootstrap=3000, seed=0, null_value=0.5)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {year}: n={len(trend)}, P(continuation)={res.point_estimate:.3f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)

    print("Building daily panel with overnight range/density quadrants...")
    daily = build_panel(full)
    print(f"Total usable trading days: {len(daily):,}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")
    run_year_check(daily, [2020, 2021, 2022, 2023, 2024, 2025])

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Primary output: conditional directional probability (P(continuation) vs. 50%), effect size,")
    print("year-by-year stability, and dev/validation OOS result -- per the v22.385 refined objective.")


if __name__ == "__main__":
    main()
