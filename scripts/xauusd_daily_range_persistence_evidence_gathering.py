"""XAU/USD track (RESEARCH_RULES.md v22.379+) -- cross-instrument test of the
daily RTH range-persistence magnitude classifier just validated on MNQ
(v22.379, decisive two-gate pass, 6/6-year replication) -- does a NY
session's own full-day range predict the FOLLOWING NY session's own
full-day range? Built and parameterized independently, no assumption
the MNQ result transfers (Part I Sec 2/22).

Distinct from the already-tested Asian-range/London-volatility screen
(v22.73, NULL, a different SESSION-PAIR construction) and the pre-NY
range/NY-volatility screen (v22.186, PROMISING/EXPLORATORY, tests one
SESSION predicting a DIFFERENT session same calendar day) -- this tests
one full NY session predicting the immediately FOLLOWING full NY
session, the direct XAU/USD analogue of MNQ's own same-session,
cross-day construction (v22.379).

Construction: NY-session-only (reusing the already-verified `build_ny_
session` infrastructure, v22.38/67/etc.), pure OHLC. Daily NY-session
range causally normalized by a trailing 20-day rolling average
(shifted, no lookahead), terciled within each block; forward target =
the FOLLOWING NY trading day's own range. Question A (magnitude) ONLY.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

RANGE_WINDOW_DAYS = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(ny: pd.DataFrame) -> pd.DataFrame:
    grp = ny.groupby("trade_date")
    daily = grp.agg(day_high=("high", "max"), day_low=("low", "min"))
    daily["ny_range"] = daily["day_high"] - daily["day_low"]
    daily.index = pd.to_datetime(list(daily.index))
    daily = daily.sort_index()
    daily["trailing_avg_range"] = daily["ny_range"].rolling(RANGE_WINDOW_DAYS, min_periods=RANGE_WINDOW_DAYS).mean().shift(1)
    daily["range_ratio"] = daily["ny_range"] / daily["trailing_avg_range"]
    daily["next_day_range"] = daily["ny_range"].shift(-1)
    return daily.dropna(subset=["range_ratio", "next_day_range"])


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    lo = daily["range_ratio"].quantile(1 / 3)
    hi = daily["range_ratio"].quantile(2 / 3)
    low = daily[daily["range_ratio"] <= lo]
    high = daily[daily["range_ratio"] > hi]
    print(f"  n LOW-range days: {len(low):,}, n HIGH-range days: {len(high):,}")
    if len(low) < 15 or len(high) < 15:
        print("  too few obs, skipping")
        return
    res = block_bootstrap_difference(high["next_day_range"].tolist(), low["next_day_range"].tolist(),
                                      block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  LOW mean next-day range: {low['next_day_range'].mean():.4f}")
    print(f"  HIGH mean next-day range: {high['next_day_range'].mean():.4f}")
    print(f"  diff={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading XAU/USD 1-minute corpus (2019-2026)...")
    full = load_range("2019-01-01", "2026-08-31")
    ny = build_ny_session(full)

    print("Building daily NY-session range-persistence panel...")
    daily = build_daily(ny)
    print(f"Total usable NY trading days: {len(daily):,}")

    dev = daily[(daily.index >= DEV_START) & (daily.index <= DEV_END)]
    val = daily[(daily.index >= VAL_START) & (daily.index <= VAL_END)]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Cross-instrument test of the daily RTH range-persistence classifier just validated on MNQ")
    print("(v22.379) -- built fresh on XAU/USD's own NY session, no assumption of transfer.")


if __name__ == "__main__":
    main()
