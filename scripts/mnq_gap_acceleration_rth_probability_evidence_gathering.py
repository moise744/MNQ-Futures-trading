"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.390+)
-- Track B, continuing under the owner's own refined objective (v22.385):
primary output is CONDITIONAL DIRECTIONAL PROBABILITY, effect size, year
-by-year stability, and dev/validation OOS result -- NOT a trading
strategy. No thresholds/entries/stops/filters engineered.

A genuinely fresh OHLC-derived condition: whether today's own overnight
gap MAGNITUDE is ACCELERATING (larger than yesterday's own gap) or
DECELERATING (smaller than yesterday's own gap) -- distinct from every
prior gap construction (gap-fill sign persistence, v22.26/43, MARGINAL;
gap-streak SIGN persistence, v22.221, NULL; gap-magnitude conditioning
of the fill tendency, v22.123, NULL -- none test the rate of CHANGE in
consecutive gap sizes as its own state).

Mechanism, both tested with equal seriousness (Part II Sec II.6, name
the loser): ACCELERATING (a growing gap size night-over-night suggests
intensifying momentum/panic, favoring CONTINUATION of the current gap's
own direction into RTH) vs. DECELERATING (a shrinking gap suggests the
move petering out, favoring REVERSAL/gap-fill) -- direction not assumed
in advance.

Construction: reuses the identical `build_daily_gaps()` computation from
v22.26 verbatim; gap_accelerating = |today's gap| > |yesterday's gap|
(a genuinely causal comparison, both gaps fully known before today's RTH
session begins); target = sign of the RTH open-to-close return. Primary
output: P(RTH direction matches today's own gap direction) tested
against a null of 0.5 via block-bootstrap on the binary match indicator,
split by ACCELERATING vs. DECELERATING.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1 entirely untouched -- a genuinely NEW
base mechanism.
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
from mnq_overnight_gap_fill_evidence_gathering import build_daily_gaps

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_panel(rth: pd.DataFrame) -> pd.DataFrame:
    daily = build_daily_gaps(rth)
    daily = daily.copy()
    daily.index = pd.to_datetime(daily.index)
    daily["prior_gap_points"] = daily["gap_points"].shift(1)
    daily["accelerating"] = daily["gap_points"].abs() > daily["prior_gap_points"].abs()
    daily["rth_ret"] = np.log(daily["rth_close"] / daily["rth_open"])
    daily = daily[(daily["gap_points"] != 0) & (daily["rth_ret"] != 0)]
    daily["match"] = (np.sign(daily["rth_ret"]) == daily["gap_direction"]).astype(int)
    return daily.dropna(subset=["prior_gap_points", "match"])


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    accel = block[block["accelerating"]]
    decel = block[~block["accelerating"]]
    print(f"  n total: {len(block):,}, ACCELERATING n={len(accel):,}, DECELERATING n={len(decel):,}")

    for name, sub in [("ACCELERATING gap", accel), ("DECELERATING gap", decel)]:
        if len(sub) < 15:
            print(f"  {name}: too few obs, skipping")
            continue
        res = block_bootstrap_mean(sub["match"].tolist(), block_size=5, n_bootstrap=3000, seed=0, null_value=0.5)
        signed_ret = (sub["rth_ret"] * sub["gap_direction"]).tolist()
        ret_res = block_bootstrap_mean(signed_ret, block_size=5, n_bootstrap=3000, seed=0, null_value=0.0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {name}: n={len(sub):,}")
        print(f"    P(continuation of gap direction)={res.point_estimate:.3f} "
              f"[CI {res.ci_low:.3f},{res.ci_high:.3f}], p(vs 0.5)={res.p_value:.4f} [{sig}]")
        print(f"    mean signed RTH return={ret_res.point_estimate:+.6f}, p={ret_res.p_value:.4f}")


def run_year_check(daily: pd.DataFrame, years: list[int]):
    print(f"\n{'=' * 90}\nYear-by-year: ACCELERATING gap's own P(continuation)\n{'=' * 90}")
    for year in years:
        sub_all = daily[(daily.index >= pd.Timestamp(f"{year}-01-01")) & (daily.index <= pd.Timestamp(f"{year}-12-31"))]
        accel = sub_all[sub_all["accelerating"]]
        if len(accel) < 15:
            print(f"  {year}: too few ACCELERATING obs (n={len(accel)}), skipping")
            continue
        res = block_bootstrap_mean(accel["match"].tolist(), block_size=5, n_bootstrap=3000, seed=0, null_value=0.5)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {year}: n={len(accel)}, P(continuation)={res.point_estimate:.3f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily panel with gap-acceleration flag...")
    daily = build_panel(rth)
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
