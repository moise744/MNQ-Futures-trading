"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.395+)
-- Track B, continuing under the owner's own refined objective (v22.385):
primary output is CONDITIONAL DIRECTIONAL PROBABILITY, effect size, year
-by-year stability, and dev/validation OOS result -- NOT a trading
strategy. No thresholds/entries/stops/filters engineered.

A genuinely fresh session-self-transition construction on XAU/USD: does
the FIRST HALF of the London session (08:00-11:59 London local) carry
directional momentum into the SECOND HALF (12:00-15:59 London local)?
Mirrors MNQ's own just-tested overnight first-half/second-half alignment
screen (v22.395, NULL) -- built and parameterized entirely fresh on
XAU/USD's own data, no assumption of transfer (Part I Sec 2/22).

Distinct from every prior XAU/USD session construction: the already
-ARTIFACT'd Asian-range/London-breakout mechanism (v22.373, a cross
-session reference-level construction with a confirmed same-date
tokyo+london lookahead defect); the already-NULL London-NY direction
alignment (v22.393, a cross-SESSION construction); the already-NULL
London-session efficiency screen (v22.202, tests smoothness not
alignment); the already-NULL London liquidity sweep-failure-reclaim
(v22.55). This screen splits a SINGLE session (London) into two
sub-windows on the SAME calendar day and tests alignment BETWEEN them --
no session-label combination of any kind, so the standing v22.373/374
causal-safety concern (same-UTC-date tokyo+london pairing) does not
apply: this uses only London-local clock time on a single, continuous
session, fully forward-only by construction.

Mechanism, both tested with equal seriousness (Part II Sec II.6, name
the loser): CONTINUATION (the London morning's own move reflects a
genuine, still-unfolding directional shift that persists into the
afternoon, consistent with London's own deep, continuous liquidity) vs.
EXHAUSTION/REVERSAL (the morning's own move, often driven by the London
open's own initial positioning, overextends and is partially unwound as
the session matures toward the NY overlap) -- direction not assumed in
advance.

Construction: for each UTC calendar date with a genuine London session,
first_half_direction = sign of the log return from the first to the last
bar in [08:00, 12:00) London local; second_half_direction = sign of the
log return from the first to the last bar in [12:00, 16:00) London
local. Primary output: P(second half matches first half's own direction)
tested against a null of 0.5 via block-bootstrap on the binary match
indicator.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025. `XAUUSD_ARLB1` remains ARTIFACT
(v22.373) and is not touched or resurrected by this genuinely new,
independent screen.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range, to_session_time

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(full: pd.DataFrame) -> pd.DataFrame:
    full = full.copy()
    london_local = to_session_time(full, "Europe/London")
    full["london_hour"] = london_local.dt.hour
    full["london_date"] = london_local.dt.date

    first_half = full[full["london_hour"].between(8, 11)]
    second_half = full[full["london_hour"].between(12, 15)]

    first_daily = first_half.groupby("london_date").agg(first_open=("open", "first"), first_close=("close", "last"), n1=("close", "size"))
    second_daily = second_half.groupby("london_date").agg(second_open=("open", "first"), second_close=("close", "last"), n2=("close", "size"))

    daily = first_daily.join(second_daily, how="inner")
    daily = daily[(daily["n1"] >= 60) & (daily["n2"] >= 60)]
    daily.index = pd.to_datetime(list(daily.index))
    daily = daily.sort_index()

    daily["first_ret"] = np.log(daily["first_close"] / daily["first_open"])
    daily["second_ret"] = np.log(daily["second_close"] / daily["second_open"])
    daily = daily[(daily["first_ret"] != 0) & (daily["second_ret"] != 0)]
    daily["match"] = (np.sign(daily["second_ret"]) == np.sign(daily["first_ret"])).astype(int)
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    print(f"  n days: {len(block):,}")
    if len(block) < 15:
        print("  too few obs, skipping")
        return

    res = block_bootstrap_mean(block["match"].tolist(), block_size=5, n_bootstrap=3000, seed=0, null_value=0.5)
    signed_ret = (block["second_ret"] * np.sign(block["first_ret"])).tolist()
    ret_res = block_bootstrap_mean(signed_ret, block_size=5, n_bootstrap=3000, seed=0, null_value=0.0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  P(2nd half continues 1st half's direction)={res.point_estimate:.3f} "
          f"[CI {res.ci_low:.3f},{res.ci_high:.3f}], p(vs 0.5)={res.p_value:.4f} [{sig}]")
    print(f"  mean signed 2nd-half return={ret_res.point_estimate:+.6f}, p={ret_res.p_value:.4f}")


def run_year_check(daily: pd.DataFrame, years: list[int]):
    print(f"\n{'=' * 90}\nYear-by-year: P(London half-alignment continuation)\n{'=' * 90}")
    for year in years:
        sub = daily[(daily.index >= pd.Timestamp(f"{year}-01-01")) & (daily.index <= pd.Timestamp(f"{year}-12-31"))]
        if len(sub) < 30:
            print(f"  {year}: too few obs, skipping")
            continue
        res = block_bootstrap_mean(sub["match"].tolist(), block_size=5, n_bootstrap=3000, seed=0, null_value=0.5)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {year}: n={len(sub)}, P(continuation)={res.point_estimate:.3f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading XAU/USD 1-minute corpus (2019-2026)...")
    full = load_range("2019-01-01", "2026-08-31")

    print("Building daily panel with London first-half/second-half direction alignment...")
    daily = build_daily(full)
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
