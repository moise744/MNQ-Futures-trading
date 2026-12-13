"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.251+)

Track B (owner-directed 2026-09-08/09, standing "continue and never stop
until we found things" instruction): the intraday-only-hold multi-day
-extreme trigger construction (the MNQ program's own strongest Track B
lead by magnitude/cost, v22.236-237, MARGINAL, statistically underpowered
but cost-surviving) applied fresh to XAU/USD -- built and parameterized
independently, no assumption of transfer. Genuinely distinct question
from the already-tested MULTI-DAY-HOLD predecessor on XAU/USD (v22.130,
NULL, no effect at all on gold) -- this uses the identical pre-market
-observable trigger but bounds the hold to a single NY session (enter at
NY open, exit at NY close), a materially different execution structure
that was never itself tested on this instrument.

Mechanism, named loser, same as the MNQ version: REVERSAL (an extreme
3-day cumulative move reflects an overshoot beginning to correct once
fresh NY liquidity arrives) vs. CONTINUATION (a genuine 3-day extreme
reflects a still-unfolding trend continuing into the next session).

Construction: NY-session-only. Trigger = 3-day cumulative NY-session
return, z-scored against a trailing 60-day distribution, computed
strictly using data through yesterday's own NY close; target = today's
own NY-session open-to-close return, signed onto the negative of the
trigger's own sign (reversal, the primary account, matching the MNQ
convention).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not
a pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline applied from the first run:
dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

ZSCORE_WINDOW_DAYS = 60
EXTREME_DECILE = 0.10
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(ny: pd.DataFrame) -> pd.DataFrame:
    daily = ny.groupby("trade_date").agg(ny_open=("open", "first"), ny_close=("close", "last"))
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()

    daily["daily_ret"] = np.log(daily["ny_close"] / daily["ny_open"])
    cum3 = daily["daily_ret"].rolling(3).sum()
    trailing_std = cum3.shift(1).rolling(ZSCORE_WINDOW_DAYS, min_periods=ZSCORE_WINDOW_DAYS).std()
    trailing_mean = cum3.shift(1).rolling(ZSCORE_WINDOW_DAYS, min_periods=ZSCORE_WINDOW_DAYS).mean()
    daily["trigger_z"] = (cum3.shift(1) - trailing_mean) / trailing_std

    daily["today_ret"] = daily["daily_ret"]
    return daily.dropna(subset=["trigger_z", "today_ret"])


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    lo = block["trigger_z"].quantile(EXTREME_DECILE)
    hi = block["trigger_z"].quantile(1 - EXTREME_DECILE)
    extreme = block[(block["trigger_z"] <= lo) | (block["trigger_z"] >= hi)].copy()
    print(f"  n extreme-trigger days: {len(extreme):,} (of {len(block):,} total)")

    for name, sign in [("REVERSAL (bet against the 3-day trigger)", -1), ("CONTINUATION (bet with the trigger)", 1)]:
        signed = (extreme["today_ret"] * np.sign(extreme["trigger_z"]) * sign).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    {name}: mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")

    print(f"  Mean |today's own NY return| among extreme-trigger days: {extreme['today_ret'].abs().mean():.6f} "
          f"(vs. {block['today_ret'].abs().mean():.6f} across all days this block) -- magnitude context")


def main():
    print("Loading XAU/USD 1-minute Dukascopy corpus...")
    full = load_range("2019-10-01", "2026-01-01")
    ny = build_ny_session(full)

    daily = build_daily_panel(ny)
    print(f"Total trading days in panel: {len(daily):,}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests the intraday-only-hold multi-day-extreme trigger (MNQ's own strongest Track B")
    print("lead, v22.236-237, MARGINAL) fresh on XAU/USD -- distinct from the already-NULL")
    print("multi-day-HOLD predecessor tested on gold (v22.130).")


if __name__ == "__main__":
    main()
